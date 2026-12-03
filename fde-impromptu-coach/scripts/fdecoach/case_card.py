"""The Case Drill case card: a local HTML page for the ten minutes off camera before the story.

It shows the fictional company, the domain and its metrics, the situation, the data reality,
the one hard constraint, the listener and what they care about, the time box, the fix carried
from the last scorecard and the story spine. The follow-ups and the interruption never appear
on it. In phase 3 (cold cases) the brief itself stays off the card: it appears on its slide,
on camera, with two minutes to prepare.
"""
from __future__ import annotations

import datetime as dt
import html
from pathlib import Path
from typing import Any, Dict

from .case import BEATS, PHASES, domains
from .config import Paths


def card_path(paths: Paths, session: Dict[str, Any]) -> Path:
    return paths.case / f"{session['date']}_Case_card.html"


def _e(text: Any) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def _mmss(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


def _spine() -> str:
    rows = "".join(f"<tr><td><b>{i} · {_e(name)}</b></td><td>{secs} s</td><td>{_e(what)}</td></tr>"
                   for i, (_, name, secs, what) in enumerate(BEATS, 1))
    return (f'<table class="spine"><tr><th>Beat</th><th>Time</th><th>What you say</th></tr>{rows}</table>'
            '<p class="hint">Beats 3 to 6 are CARE: Clarity, Alignment, Reality, Execution.</p>')


def render(session: Dict[str, Any]) -> str:
    c = session.get("case") or {}
    lst = c.get("listener") or {}
    ph = PHASES[int(session.get("phase", 1))]
    date = dt.date.fromisoformat(session["date"])
    story = int(session["story_seconds"])
    metrics = (domains().get(session.get("domain") or "") or {}).get("metrics") or []
    fix = session.get("carry_fix") or "First case: no fix yet. Say your headline in the first 20 seconds."
    focus = f'<div class="card"><b>This week\'s focus:</b> {_e(session["focus"])}</div>' if session.get("focus") else ""
    box = (f"The story runs {_mmss(story)}"
           + (", with an interruption somewhere between 1:30 and 2:30" if session.get("interrupt_at") else "")
           + ", then three follow-ups of 75 seconds each and one question back (30 s).")
    if session.get("cold"):
        brief = ('<div class="card cold"><b>Cold case.</b> The brief appears on its slide, on camera, with two '
                 'minutes to prepare. Warm up with the spine below; nothing to read until then.</div>')
    elif session.get("kind") == "story":
        brief = (f'<div class="card"><div class="label">Your story</div><p class="big">{_e(c.get("situation"))}</p>'
                 f'<p>{_e(c.get("data_reality"))}</p><p><b>Constraint:</b> {_e(c.get("constraint"))}</p>'
                 f'<p><b>Listener:</b> {_e(lst.get("role"))}, who cares about {_e(lst.get("cares"))}.</p></div>')
    else:
        brief = (
            f'<div class="card"><div class="label">The company (fictional)</div>'
            f'<p class="big"><b>{_e(c.get("company"))}</b>: {_e(c.get("company_profile"))}</p>'
            f'<p><b>Situation.</b> {_e(c.get("situation"))}</p>'
            f'<p><b>Data reality.</b> {_e(c.get("data_reality"))}</p>'
            f'<p><b>Hard constraint ({_e(c.get("constraint_kind"))}).</b> {_e(c.get("constraint"))}</p>'
            f'<p><b>Listener.</b> {_e(lst.get("role"))}, who cares about {_e(lst.get("cares"))}.</p>'
            f'<p class="ask"><b>The ask.</b> {_e(c.get("ask"))}</p></div>'
            + (f'<p class="hint">Speak in the domain\'s own metrics: {_e(", ".join(metrics))}.</p>' if metrics else ""))
    brief_note = (f'<p class="hint">Targeting: {_e(session["brief"])}</p>' if session.get("brief") else "")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Case Drill · Day {_e(session.get('day_number'))} · {_e(session.get('domain_label'))}</title>
<style>
  body {{ font: 17px/1.5 -apple-system, "Segoe UI", Calibri, sans-serif; color: #0B2545; margin: 0; background: #F1F6FD; }}
  main {{ max-width: 900px; margin: 0 auto; padding: 32px 24px 64px; }}
  .label {{ color: #1F5FBF; font-weight: 700; letter-spacing: .12em; font-size: 13px; text-transform: uppercase; }}
  h1 {{ font-size: 34px; margin: 6px 0 2px; }} h2 {{ font-size: 20px; margin: 28px 0 8px; }}
  .sub {{ color: #5B6B7F; }} .card {{ background: #fff; border-radius: 10px; padding: 18px 22px; margin: 14px 0; }}
  .big {{ font-size: 20px; }} .ask {{ font-size: 19px; }} .cold {{ border-left: 4px solid #1F5FBF; }}
  .fix {{ background: #DCE7F7; border-radius: 10px; padding: 14px 18px; margin: 14px 0; }}
  .hint {{ color: #5B6B7F; font-size: 15px; }}
  table.spine {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 10px; overflow: hidden; }}
  .spine th, .spine td {{ text-align: left; padding: 8px 12px; border-top: 1px solid #DCE7F7; vertical-align: top; }}
  .spine th {{ background: #DCE7F7; font-size: 14px; }}
  textarea {{ width: 100%; min-height: 140px; font: inherit; padding: 10px; border: 1px solid #DCE7F7; border-radius: 8px; box-sizing: border-box; }}
  code {{ background: #DCE7F7; padding: 1px 6px; border-radius: 4px; font-size: 14px; }}
  footer {{ color: #8A98A9; font-size: 13px; margin-top: 36px; }}
</style></head>
<body><main>
<div class="label">Case Drill · Day {_e(session.get('day_number'))} · Phase {_e(session.get('phase'))} {_e(ph['name'])}</div>
<h1>{_e(session.get('domain_label'))}</h1>
<div class="sub">{_e(date.strftime('%A %d %B %Y'))} · about 10 minutes to prepare, off camera</div>
<div class="fix"><b>Carry today:</b> {_e(fix)}</div>
{focus}
<h2>1 · The case</h2>
{brief}{brief_note}
<h2>2 · The time box</h2>
<p>{_e(box)} The follow-ups stay hidden until their slides: one from the listener's seat, one technical
skeptic, one on people or the domain.</p>
<h2>3 · The story spine</h2>
{_spine()}
<h2>4 · Your notes</h2>
<textarea id="notes" placeholder="Hook: ...&#10;Headline: ...&#10;Value math: baseline → target → value vs cost to serve"></textarea>
<p class="hint">Kept in this browser only. Five keywords beat a script.</p>
<h2>5 · Then record</h2>
<p>Start with <code>fde-coach case session</code>, or type <code>/case</code> in Claude Code.</p>
<footer>Every company here is fictional. Never name a real client or your employer on camera.</footer>
</main>
<script>
try {{
  var box = document.getElementById("notes"), key = "fde-case-notes-{_e(session['date'])}";
  box.value = localStorage.getItem(key) || "";
  box.addEventListener("input", function () {{ try {{ localStorage.setItem(key, box.value); }} catch (e) {{}} }});
}} catch (e) {{}}
</script>
</body></html>
"""


def write(paths: Paths, session: Dict[str, Any]) -> Path:
    out = card_path(paths, session)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name("." + out.name + ".tmp")
    tmp.write_text(render(session), encoding="utf-8")
    tmp.replace(out)
    return out
