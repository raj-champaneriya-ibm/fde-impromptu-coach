#!/usr/bin/env python3
"""Stand-in for the local transcribers used by the tests: answers like whisper.cpp's whisper-cli
(-oj -of PREFIX writes PREFIX.json) or like the mlx_whisper CLI (--output-dir D --output-name N
writes D/N.json), with word timestamps.

The words come from FAKE_WHISPER_WORDS (a JSON file of [start, end, "word"] triples); without it,
one short sentence. FAKE_WHISPER_FAIL=1 exits with an error.
"""
import json
import os
import sys


def arg(name: str) -> str:
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else ""


def main() -> int:
    if os.environ.get("FAKE_WHISPER_FAIL") == "1":
        print("model failed to load", file=sys.stderr)
        return 1
    if os.environ.get("FAKE_WHISPER_WORDS"):
        with open(os.environ["FAKE_WHISPER_WORDS"], encoding="utf-8") as fh:
            words = json.load(fh)
    else:
        words = [[16.0 + i * 0.4, 16.3 + i * 0.4, w] for i, w in enumerate("I recommend we start small.".split())]
    if "-oj" in sys.argv:
        data = {"result": {"language": "en"},
                "transcription": [{"offsets": {"from": int(s * 1000), "to": int(e * 1000)}, "text": " " + w}
                                  for s, e, w in words]}
        out = arg("-of") + ".json"
    else:
        data = {"text": " ".join(w for _, _, w in words), "language": "en",
                "segments": [{"start": words[0][0], "end": words[-1][1],
                              "words": [{"word": " " + w, "start": s, "end": e, "probability": 0.9}
                                        for s, e, w in words]}]}
        out = os.path.join(arg("--output-dir"), arg("--output-name") + ".json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(data, fh)
    return 0


if __name__ == "__main__":
    sys.exit(main())
