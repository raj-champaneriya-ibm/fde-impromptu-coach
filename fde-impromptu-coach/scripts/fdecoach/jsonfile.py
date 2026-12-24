"""Reads and writes the coach's JSON files, so that a failed read never costs the learner a file.

A read can fail for a moment, for example while another program saves the file. load() therefore reads up to four times
before it says what is wrong:

- Unreadable. The file is there, but the reads fail or its content keeps changing. That says nothing about the content,
  so nobody may save over it.
- Damaged. The last two reads gave the same bytes, and they are not a JSON object. Another read cannot help.

load_state() is for the files that only the coach writes. It moves a damaged file to a new name, tells the learner and
starts again. For a file that the learner edits, such as config.json, call load() and show the error.
"""
from __future__ import annotations

import itertools
import json
import logging
import os
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

log = logging.getLogger("fdecoach")

WAITS = (0.2, 0.5, 1.0)             # seconds before the second, third and fourth read
ASIDE = ".corrupt"                  # history.json becomes history.json.corrupt-20261001-053000


class ReadError(RuntimeError):
    """The file is there and load() cannot return it. The file has not been changed."""

    def __init__(self, path: Path, message: str):
        super().__init__(message)
        self.path = path


class Unreadable(ReadError):
    def __init__(self, path: Path, reason: str):
        super().__init__(path, f"Could not read {path}: {reason}. The file has not been changed.")
        self.reason = reason


class Damaged(ReadError):
    def __init__(self, path: Path, reason: str, raw: bytes):
        super().__init__(path, f"{path} is not valid JSON: {reason}. The file has not been changed.")
        self.reason, self.raw = reason, raw


def _parse(raw: bytes) -> Dict[str, Any]:
    data = json.loads(raw.decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("it does not hold a JSON object")
    return data


def _reason(exc: Exception) -> str:
    return (exc.strerror if isinstance(exc, OSError) else None) or str(exc)


def load(path: Path) -> Dict[str, Any]:
    """The JSON object in `path`. Raises FileNotFoundError when there is no file, and a ReadError when the file is
    unreadable or damaged."""
    before: Optional[bytes] = None
    raw: Optional[bytes] = None
    reason = ""
    for wait in (0.0,) + WAITS:
        if wait:
            time.sleep(wait)
        before, raw = raw, None
        try:
            raw = path.read_bytes()
            return _parse(raw)
        except FileNotFoundError:
            raise
        except (OSError, ValueError) as exc:
            reason = _reason(exc)
            log.debug("reading %s failed: %s", path, reason)
    if raw is None:
        raise Unreadable(path, reason)
    if raw != before:
        raise Unreadable(path, "another program is still writing it")
    raise Damaged(path, reason, raw)


def load_state(path: Path, default: Any = None) -> Any:
    """load() for a file that only the coach writes: `default` when it is missing, or damaged and set aside."""
    try:
        return load(path)
    except FileNotFoundError:
        return default
    except Damaged as exc:
        kept = _set_aside(exc)
        if kept is not None:
            from . import macos
            from .config import APP_NAME
            log.error("%s is not valid JSON (%s). The coach kept it as %s", path, exc.reason, kept)
            macos.notify(APP_NAME, f"{path.name} was damaged. The coach kept it as {kept.name} and started a new file. "
                                   "Run: fde-coach doctor")
        return default


def _set_aside(damaged: Damaged) -> Optional[Path]:
    """Give the file a name that nothing overwrites. Returns None when another command has just done so."""
    path = damaged.path
    stem = f"{path.name}{ASIDE}-{time.strftime('%Y%m%d-%H%M%S')}"
    names = itertools.chain([stem], (f"{stem}-{n}" for n in itertools.count(2)))
    target = next(t for t in map(path.with_name, names) if not t.exists())
    try:
        if path.read_bytes() != damaged.raw:
            raise Unreadable(path, "it changed during the read")
        path.rename(target)
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise Unreadable(path, f"it is damaged and cannot be renamed ({_reason(exc)})") from exc
    return target


def check(files: Sequence[Path], folders: Sequence[Path]) -> List[str]:
    """For `fde-coach doctor`: the files that load() cannot return, and the damaged ones in `folders`."""
    problems = []
    for path in files:
        try:
            load(path)
        except FileNotFoundError:
            continue
        except ReadError as exc:
            problems.append(str(exc))
    kept = sorted(p for folder in folders for p in folder.glob(f"*{ASIDE}*"))
    return problems + [f"{p} is a damaged file that the coach set aside." for p in kept]


def write(path: Path, data: Any) -> None:
    """Writes beside the file and then swaps the two, so that no reader sees half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)
