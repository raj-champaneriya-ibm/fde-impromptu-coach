"""History, streaks, difficulty level, runtime state and inter-process locks."""
from __future__ import annotations

import contextlib
import datetime as dt
import fcntl
import json
import os
from pathlib import Path
from typing import Any, Dict, FrozenSet, Iterator, List, Optional, Sequence, Union

from .config import Paths

WEEKDAY_NAMES = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")   # date.weekday() order


def parse_days(value: Union[None, str, Sequence[str]]) -> Optional[FrozenSet[int]]:
    """A practice's `days` setting as weekday numbers (Mon = 0). Accepts a list of day names
    (["Mon", "Wed"]) or a range ("Mon-Fri"). None, empty or all seven days mean every day."""
    if value is None or value == "" or value == []:
        return None
    items = [value] if isinstance(value, str) else list(value)
    out = set()
    for item in items:
        text = str(item).strip()
        lo, sep, hi = text.partition("-")
        ends = [lo, hi] if sep else [lo]
        nums = []
        for end in ends:
            key = end.strip().lower()[:3]
            names = [n.lower() for n in WEEKDAY_NAMES]
            if key not in names:
                raise ValueError(f"unknown day {end!r} (use Mon, Tue, Wed, Thu, Fri, Sat, Sun or a range like Mon-Fri)")
            nums.append(names.index(key))
        if sep:
            a, b = nums
            out.update(range(a, b + 1) if a <= b else list(range(a, 7)) + list(range(0, b + 1)))
        else:
            out.add(nums[0])
    return None if len(out) == 7 else frozenset(out)


def day_names(days: Optional[FrozenSet[int]]) -> List[str]:
    return [WEEKDAY_NAMES[d] for d in sorted(days)] if days else list(WEEKDAY_NAMES)


def today() -> dt.date:
    override = os.environ.get("FDE_COACH_TODAY")
    if override:
        return dt.date.fromisoformat(override)
    if os.environ.get("FDE_COACH_NOW"):
        return now().date()
    return dt.date.today()


def now() -> dt.datetime:
    override = os.environ.get("FDE_COACH_NOW")
    if override:
        return dt.datetime.fromisoformat(override)
    return dt.datetime.now()


def _read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        backup = path.with_suffix(path.suffix + ".corrupt")
        try:
            path.replace(backup)
        except OSError:
            pass
        return default


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# --------------------------------------------------------------------------- locks

class LockBusy(RuntimeError):
    pass


@contextlib.contextmanager
def file_lock(paths: Paths, name: str, blocking: bool = False) -> Iterator[None]:
    paths.ensure()
    lock_path = paths.locks / f"{name}.lock"
    fh = open(lock_path, "a+")
    try:
        flags = fcntl.LOCK_EX if blocking else fcntl.LOCK_EX | fcntl.LOCK_NB
        try:
            fcntl.flock(fh.fileno(), flags)
        except BlockingIOError as exc:
            raise LockBusy(name) from exc
        fh.seek(0)
        fh.truncate()
        fh.write(str(os.getpid()))
        fh.flush()
        yield
    finally:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        finally:
            fh.close()


def lock_is_held(paths: Paths, name: str) -> bool:
    try:
        with file_lock(paths, name):
            return False
    except LockBusy:
        return True


# --------------------------------------------------------------------------- history

def period_start(date: dt.date, cadence: str = "daily") -> dt.date:
    """The date a session is filed under. Daily practices: the day itself. Weekly practices
    (Weekend Stage): the Saturday of that Monday-to-Sunday week, so a Sunday catch-up or a
    midweek take lands on the same weekend as Saturday."""
    if cadence == "weekly":
        return date + dt.timedelta(days=5 - date.weekday())
    return date


class History:
    """sessions keyed by ISO date. A session is 'recorded' once a video is saved.
    `file` points the same store at another state file (pronunciation practice);
    `cadence` "weekly" keys sessions by their weekend and counts the streak in weeks;
    `days` (weekday numbers) limits a daily streak to those days: the others never break it."""

    def __init__(self, paths: Paths, file: Optional[Path] = None, cadence: str = "daily",
                 days: Optional[FrozenSet[int]] = None):
        self.paths = paths
        self.file = file or paths.history
        self.cadence = cadence
        self.days = days
        self.data: Dict[str, Any] = _read_json(self.file, {"version": 1, "sessions": {}})
        self.data.setdefault("sessions", {})

    def save(self) -> None:
        # Embed the computed streak so raw readers of the state file see the
        # same numbers the CLI reports (unrecorded days never count).
        snapshot = streaks(self)
        snapshot["as_of"] = today().isoformat()
        self.data["streak"] = snapshot
        _write_json(self.file, self.data)

    @property
    def sessions(self) -> Dict[str, Dict[str, Any]]:
        return self.data["sessions"]

    def get(self, date: dt.date) -> Optional[Dict[str, Any]]:
        return self.sessions.get(date.isoformat())

    def put(self, session: Dict[str, Any]) -> None:
        self.sessions[session["date"]] = session

    def remove(self, date: dt.date) -> None:
        self.sessions.pop(date.isoformat(), None)

    def recorded_dates(self) -> List[dt.date]:
        return sorted(dt.date.fromisoformat(k) for k, s in self.sessions.items() if s.get("recorded"))

    def completed_before(self, date: dt.date) -> int:
        return sum(1 for d in self.recorded_dates() if d < date)

    def all_questions(self, exclude_date: Optional[dt.date] = None) -> List[Dict[str, Any]]:
        out: List[Dict[str, Any]] = []
        for key in sorted(self.sessions):
            if exclude_date and key == exclude_date.isoformat():
                continue
            for q in self.sessions[key].get("questions", []):
                item = dict(q)
                item["date"] = key
                out.append(item)
        return out

    def category_counts(self, exclude_date: Optional[dt.date] = None) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for q in self.all_questions(exclude_date):
            counts[q.get("category", "")] = counts.get(q.get("category", ""), 0) + 1
        return counts

    def pending_uploads(self) -> List[Dict[str, Any]]:
        out = []
        for key in sorted(self.sessions):
            s = self.sessions[key]
            yt = s.get("youtube") or {}
            if s.get("recorded") and s.get("video_path") and yt.get("status") in ("pending", "failed"):
                out.append(s)
        return out


def streaks(history: History, on: Optional[dt.date] = None) -> Dict[str, Any]:
    """current: consecutive recorded days ending today, or ending yesterday if today
    is not recorded yet (the streak is still alive until midnight). A weekly history
    counts weekends instead (weekly_streaks)."""
    on = on or today()
    if getattr(history, "cadence", "daily") == "weekly":
        return weekly_streaks(history, on)
    if getattr(history, "days", None):
        return practice_day_streaks(history, on, history.days)
    days = set(history.recorded_dates())
    cursor = on if on in days else on - dt.timedelta(days=1)
    current = 0
    while cursor in days:
        current += 1
        cursor -= dt.timedelta(days=1)
    best = run = 0
    prev: Optional[dt.date] = None
    for d in sorted(days):
        run = run + 1 if prev and d - prev == dt.timedelta(days=1) else 1
        best = max(best, run)
        prev = d
    yesterday = on - dt.timedelta(days=1)
    broken = bool(days) and on not in days and yesterday not in days and current == 0
    return {
        "current": current,
        "best": best,
        "total": len(days),
        "recorded_today": on in days,
        "broken": broken,
    }


def previous_practice_day(date: dt.date, days: FrozenSet[int]) -> dt.date:
    """The last practice day strictly before `date`."""
    d = date - dt.timedelta(days=1)
    while d.weekday() not in days:
        d -= dt.timedelta(days=1)
    return d


def practice_day_streaks(history: History, on: dt.date, days: FrozenSet[int]) -> Dict[str, Any]:
    """current: consecutive recorded practice days ending today, or ending the last practice day
    while today is still open or an off day. Off days neither break nor extend it; a session
    recorded on an off day (a weekend bonus) counts in `total` only."""
    recorded = set(history.recorded_dates())
    practice = sorted(d for d in recorded if d.weekday() in days)
    cursor = on if on in recorded and on.weekday() in days else previous_practice_day(on, days)
    current = 0
    while cursor in recorded:
        current += 1
        cursor = previous_practice_day(cursor, days)
    best = run = 0
    prev: Optional[dt.date] = None
    for d in practice:
        run = run + 1 if prev and previous_practice_day(d, days) == prev else 1
        best = max(best, run)
        prev = d
    return {
        "current": current,
        "best": best,
        "total": len(recorded),
        "unit": "day",
        "recorded_today": on in recorded,
        "practice_day": on.weekday() in days,
        "days": day_names(days),
        "broken": bool(practice) and current == 0 and on not in recorded,
    }


def weekly_streaks(history: History, on: Optional[dt.date] = None) -> Dict[str, Any]:
    """current: consecutive recorded weekends ending this one, or ending last weekend while
    this week is still open (Monday to Sunday). Sessions are keyed by their Saturday."""
    on = on or today()
    week = period_start(on, "weekly")
    step = dt.timedelta(days=7)
    weeks = {period_start(d, "weekly") for d in history.recorded_dates()}
    cursor = week if week in weeks else week - step
    current = 0
    while cursor in weeks:
        current += 1
        cursor -= step
    best = run = 0
    prev: Optional[dt.date] = None
    for w in sorted(weeks):
        run = run + 1 if prev and w - prev == step else 1
        best = max(best, run)
        prev = w
    broken = bool(weeks) and week not in weeks and (week - step) not in weeks and current == 0
    return {
        "current": current,
        "best": best,
        "total": len(weeks),
        "unit": "week",
        "recorded_today": week in weeks,       # same key as the daily streak: "this period is done"
        "recorded_this_week": week in weeks,
        "broken": broken,
    }


def level_for(history: History, cfg: Dict[str, Any], runtime: "Runtime", on: Optional[dt.date] = None) -> int:
    on = on or today()
    done = history.completed_before(on)
    base = int(cfg.get("start_level", 2)) + done // max(1, int(cfg.get("sessions_per_level", 6)))
    adjust = int(runtime.data.get("level_adjust", 0))
    return max(1, min(5, base + adjust))


def difficulty_curve(level: int, n: int) -> List[int]:
    offsets = [0, 0, 1, 1, 2]
    while len(offsets) < n:
        offsets.append(offsets[-1])
    return [max(1, min(5, level + o)) for o in offsets[:n]]


# --------------------------------------------------------------------------- runtime

class Runtime:
    """Small mutable state: reminder bookkeeping, snooze, calibration."""

    def __init__(self, paths: Paths):
        self.paths = paths
        self.data: Dict[str, Any] = _read_json(paths.runtime, {})

    def save(self) -> None:
        _write_json(self.paths.runtime, self.data)

    def fired_today(self, date: dt.date) -> List[str]:
        fired = self.data.setdefault("reminders_fired", {})
        for key in list(fired):
            if key < (date - dt.timedelta(days=7)).isoformat():
                fired.pop(key)
        return fired.setdefault(date.isoformat(), [])

    def snooze_until(self) -> Optional[dt.datetime]:
        raw = self.data.get("snooze_until")
        return dt.datetime.fromisoformat(raw) if raw else None

    def set_snooze(self, until: Optional[dt.datetime]) -> None:
        self.data["snooze_until"] = until.isoformat(timespec="seconds") if until else None
