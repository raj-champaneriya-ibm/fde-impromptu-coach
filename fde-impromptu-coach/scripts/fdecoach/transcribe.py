"""Local speech-to-text with word timestamps, behind one function: transcribe().

Both engines run on the Mac, so no transcription service gets the audio:

* mlx-whisper (`mlx_whisper` CLI; Apple Silicon): word timestamps from Whisper's own alignment.
  Install: `brew install ffmpeg`, then `uv tool install mlx-whisper` (or `pipx install mlx-whisper`).
* whisper.cpp (`whisper-cli` from Homebrew): one word per segment (`-ml 1 -sow`) from a 16 kHz WAV
  that ffmpeg extracts first. Install: `brew install ffmpeg whisper-cpp` and a ggml model file.

`transcription.engine` picks one; "auto" tries mlx-whisper first. Whisper tends to drop "um" and
"uh", so both get a filler-laden initial prompt that keeps them in the transcript. Case Drill uses
this for its delivery metrics and the coach's evidence; Weekend Stage can reuse it as it is.
"""
from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from . import audio, jsonfile, macos
from .state import now

log = logging.getLogger("fdecoach")

ENGINES = ("mlx-whisper", "whisper-cpp")
EXECUTABLES = {"mlx-whisper": "mlx_whisper", "whisper-cpp": "whisper-cli"}
FILLER_PROMPT = "Umm, so, uh, let me think, like, hmm. Okay, um, I mean, you know, so basically, uh, here's my answer."
INSTALL_HINT = ("brew install ffmpeg, then uv tool install mlx-whisper (or pipx install mlx-whisper); or "
                "brew install whisper-cpp with a ggml model at transcription.whisper_cpp_model")
_NON_SPEECH = re.compile(r"^[\[(].*[\])]$")


class TranscriberMissing(RuntimeError):
    """No local engine is installed (or ffmpeg is missing): self-scoring still works."""


class TranscribeError(RuntimeError):
    """The engine ran and failed."""


def settings(cfg: Dict[str, Any]) -> Dict[str, Any]:
    return cfg.get("transcription") or {}


def _discover(name: str, configured: str = "") -> Optional[str]:
    candidates = [str(Path(configured).expanduser())] if configured else []
    if os.environ.get("FDE_COACH_NO_TOOL_DISCOVERY") != "1":   # tests never pick up a real engine
        home = Path.home()
        candidates += [shutil.which(name) or "", str(home / ".local/bin" / name), f"/opt/homebrew/bin/{name}",
                       f"/usr/local/bin/{name}"]
    for c in candidates:
        if c and os.path.isfile(c) and os.access(c, os.X_OK):
            return c
    return None


def _ffmpeg() -> Optional[str]:
    return audio.ffmpeg_path() or _discover("ffmpeg")


def find_engine(cfg: Dict[str, Any]) -> Tuple[Optional[Dict[str, str]], str]:
    """({engine, exe, model}, "") for the engine to use, or (None, why not)."""
    st = settings(cfg)
    choice = str(st.get("engine", "auto")).lower()
    if choice == "none":
        return None, "transcription.engine is none"
    order = ENGINES if choice == "auto" else (choice,)
    if any(e not in ENGINES for e in order):
        return None, f"unknown transcription.engine {choice!r} (auto, mlx-whisper, whisper-cpp or none)"
    reasons: List[str] = []
    for engine in order:
        key = "mlx_whisper_path" if engine == "mlx-whisper" else "whisper_cpp_path"
        exe = _discover(EXECUTABLES[engine], str(st.get(key) or ""))
        if not exe:
            reasons.append(f"{EXECUTABLES[engine]} not found")
            continue
        if engine == "mlx-whisper":
            return {"engine": engine, "exe": exe, "model": str(st.get("mlx_model") or "mlx-community/whisper-large-v3-turbo")}, ""
        model = Path(str(st.get("whisper_cpp_model") or "")).expanduser()
        if not model.is_file():
            reasons.append(f"whisper.cpp model not found at {model}")
            continue
        return {"engine": engine, "exe": exe, "model": str(model)}, ""
    return None, "; ".join(reasons)


def doctor_line(cfg: Dict[str, Any]) -> Tuple[bool, str]:
    eng, why = find_engine(cfg)
    if eng is None:
        return False, f"not installed ({why}). Case Drill keeps your own scores only. Install: {INSTALL_HINT}"
    ff = _ffmpeg() or (macos.dry_run() and "dry-run")
    if not ff:
        return False, f"{eng['engine']} found, but ffmpeg is missing. Run: brew install ffmpeg"
    return True, f"{eng['engine']} ({eng['exe']}, model {eng['model']})"


# --------------------------------------------------------------------------- parsing

def _word(text: str, start: float, end: float) -> Optional[Dict[str, Any]]:
    w = str(text).strip()
    if not w or _NON_SPEECH.match(w):
        return None
    return {"w": w, "s": round(float(start), 2), "e": round(float(max(end, start)), 2)}


def _merge_punctuation(words: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for w in words:
        if out and not re.search(r"[A-Za-z0-9]", w["w"]):
            out[-1]["w"] += w["w"]
            out[-1]["e"] = max(out[-1]["e"], w["e"])
        else:
            out.append(w)
    return out


def parse_mlx(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    words = []
    for seg in data.get("segments") or []:
        for w in seg.get("words") or []:
            item = _word(w.get("word", ""), w.get("start", 0.0), w.get("end", 0.0))
            if item:
                words.append(item)
    return _merge_punctuation(words)


def parse_whisper_cpp(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    words = []
    for seg in data.get("transcription") or []:
        off = seg.get("offsets") or {}
        item = _word(seg.get("text", ""), float(off.get("from", 0)) / 1000.0, float(off.get("to", 0)) / 1000.0)
        if item:
            words.append(item)
    return _merge_punctuation(words)


# --------------------------------------------------------------------------- running

def _env() -> Dict[str, str]:
    env = dict(os.environ)
    env["PATH"] = os.pathsep.join(["/opt/homebrew/bin", "/usr/local/bin", str(Path.home() / ".local/bin"),
                                   env.get("PATH", "/usr/bin:/bin")])
    return env


def _run(cmd: List[str], cfg: Dict[str, Any]) -> None:
    timeout = int(settings(cfg).get("timeout_seconds", 1800))
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=_env())
    except subprocess.TimeoutExpired as exc:
        raise TranscribeError(f"{Path(cmd[0]).name} timed out after {timeout} s") from exc
    if proc.returncode != 0:
        raise TranscribeError(f"{Path(cmd[0]).name} exited {proc.returncode}: {(proc.stderr or proc.stdout)[-300:]}")


def _wav(media: Path, work: Path) -> Path:
    out = work / "audio16k.wav"
    if macos.dry_run():
        out.write_bytes(b"RIFF")
        return out
    ff = _ffmpeg()
    if not ff:
        raise TranscriberMissing("ffmpeg not found (brew install ffmpeg)")
    _run([ff, "-y", "-loglevel", "error", "-i", str(media), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le",
          str(out)], {})
    return out


def _engine_output(path: Path) -> Dict[str, Any]:
    try:
        return jsonfile.load(path)
    except FileNotFoundError:
        return {}


def transcribe(media: Path, cfg: Dict[str, Any]) -> Dict[str, Any]:
    """The words spoken in `media`, with start and end times in seconds from its start."""
    eng, why = find_engine(cfg)
    if eng is None:
        raise TranscriberMissing(why)
    if not macos.dry_run() and not _ffmpeg():
        raise TranscriberMissing("ffmpeg not found (brew install ffmpeg)")
    lang = str(settings(cfg).get("language") or "en")
    with tempfile.TemporaryDirectory(prefix="fdecoach-stt-") as tmp:
        work = Path(tmp)
        if eng["engine"] == "mlx-whisper":
            _run([eng["exe"], str(media), "--model", eng["model"], "--word-timestamps", "True", "--output-format",
                  "json", "--output-dir", str(work), "--output-name", "words", "--language", lang,
                  "--initial-prompt", FILLER_PROMPT, "--verbose", "False"], cfg)
            words = parse_mlx(_engine_output(work / "words.json"))
        else:
            wav = _wav(media, work)
            _run([eng["exe"], "-m", eng["model"], "-f", str(wav), "-l", lang, "-ml", "1", "-sow", "-oj",
                  "-of", str(work / "words"), "-np", "--prompt", FILLER_PROMPT], cfg)
            words = parse_whisper_cpp(_engine_output(work / "words.json"))
    if not words:
        raise TranscribeError(f"{eng['engine']} returned no words")
    return {"engine": eng["engine"], "model": eng["model"], "language": lang, "words": words,
            "text": " ".join(w["w"] for w in words), "duration": words[-1]["e"],
            "created_at": now().isoformat(timespec="seconds")}


def save(path: Path, transcript: Dict[str, Any]) -> Path:
    jsonfile.write(path, transcript)
    return path


def load(path: Path) -> Optional[Dict[str, Any]]:
    data = jsonfile.load_state(path)
    return data if isinstance(data, dict) and data.get("words") else None


def mmss(seconds: float) -> str:
    s = max(0, int(seconds))
    return f"{s // 60}:{s % 60:02d}"


def timed_lines(words: List[Dict[str, Any]], max_words: int = 18) -> List[str]:
    """`[m:ss] text` lines, broken at sentence ends or every max_words words (the coach quotes these)."""
    lines: List[str] = []
    cur: List[Dict[str, Any]] = []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or re.search(r"[.?!]$", w["w"]):
            lines.append(f"[{mmss(cur[0]['s'])}] " + " ".join(x["w"] for x in cur))
            cur = []
    if cur:
        lines.append(f"[{mmss(cur[0]['s'])}] " + " ".join(x["w"] for x in cur))
    return lines
