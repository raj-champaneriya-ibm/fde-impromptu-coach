"""The Case Drill case card and companion draw.io problem-space map for the ten minutes off
camera before the story.

Writes both a local HTML card (`YYYY-MM-DD_Case_card.html`) and a draw.io problem-space diagram
(`YYYY-MM-DD_Case_problem.drawio`). Together they show the fictional company, the domain and its
metrics, the situation, the data reality, the one hard constraint, the listener and what they
care about, the time box, the fix carried from the last scorecard, the story spine and an empty
*Your Call* keyword canvas. The follow-ups, the interruption and any solution architecture never
appear on either file. In phase 3 (cold cases) the brief stays off the card and no diagram is
written until the day is recorded: the brief appears on its slide, on camera, with two minutes
to prepare.
"""
from __future__ import annotations

import datetime as dt
import html
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional

from .case import BEATS, PHASES, domains, is_story
from .config import Paths

MESSY_HINTS = ("disagree", "free text", "late", "missing", "drop", "patchy", "scanned", "screenshot",
               "spreadsheet", "black box", "by hand", "no categories", "wrong", "gap", "paper", "pdf")


def card_path(paths: Paths, session: Dict[str, Any]) -> Path:
    return paths.case / f"{session['date']}_Case_card.html"


def diagram_path(paths: Paths, session: Dict[str, Any]) -> Path:
    return paths.case / f"{session['date']}_Case_problem.drawio"


def _cold_hidden(session: Dict[str, Any]) -> bool:
    return bool(session.get("cold")) and not bool(session.get("recorded"))


def _e(text: Any) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def _mmss(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


def _box_text(session: Dict[str, Any]) -> str:
    story = int(session["story_seconds"])
    return (f"The story runs {_mmss(story)}"
            + (", with an interruption somewhere between 1:30 and 2:30" if session.get("interrupt_at") else "")
            + ", then three follow-ups of 75 seconds each and one question back (30 s).")


def _carry_fix(session: Dict[str, Any]) -> str:
    return str(session.get("carry_fix") or "First case: no fix yet. Say your headline in the first 20 seconds.")


def _data_clauses(text: Any) -> List[str]:
    """Split `data_reality` into 1-3 readable clauses without losing a word."""
    raw = re.sub(r"\s+", " ", str(text or "")).strip()
    if not raw:
        return ["Data sources and quality not specified."]
    semi = [p.strip(" .") for p in raw.split(";") if p.strip(" .")]
    parts: List[str] = []
    for chunk in semi:
        if len(parts) < 2 and len(chunk.split()) > 14:
            sub = re.split(r",\s+(?:and|but|while)\s+", chunk, maxsplit=1)
            if len(sub) == 2 and all(s.strip(" .") for s in sub):
                parts.extend(s.strip(" .") for s in sub)
                continue
        parts.append(chunk)
    if len(parts) > 3:
        parts = parts[:2] + ["; ".join(parts[2:])]
    return [p + "." if p and p[-1] not in ".!?" else p for p in parts]


def _is_messy(clause: str) -> bool:
    low = clause.lower()
    return any(h in low for h in MESSY_HINTS)


def _indent_xml(elem: ET.Element, level: int = 0) -> None:
    pad = "\n" + "  " * level
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = pad + "  "
        for child in elem:
            _indent_xml(child, level + 1)
        if not elem[-1].tail or not elem[-1].tail.strip():
            elem[-1].tail = pad
    if level and (not elem.tail or not elem.tail.strip()):
        elem.tail = pad


def render_diagram(session: Dict[str, Any]) -> str:
    """Build a valid mxGraph (.drawio) problem-space diagram + empty Your Call canvas."""
    c = session.get("case") or {}
    lst = c.get("listener") or {}
    role = str(lst.get("role") or "Interviewer")
    cares = str(lst.get("cares") or "")
    ph = PHASES[int(session.get("phase", 1))]
    story_mode = is_story(session)
    metrics = (domains().get(session.get("domain") or "") or {}).get("metrics") or []
    fix = _carry_fix(session)
    focus = str(session.get("focus") or "").strip()

    mxfile = ET.Element("mxfile", host="fde-coach")
    diag = ET.SubElement(mxfile, "diagram", id=f"case-{session['date']}", name="Problem Space")
    model = ET.SubElement(
        diag, "mxGraphModel",
        dx="1400", dy="840", grid="1", gridSize="10", guides="1", tooltips="1",
        connect="1", arrows="1", fold="1", page="1", pageScale="1",
        pageWidth="1440", pageHeight="840", math="0", shadow="0",
    )
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")

    def vertex(cid: str, x: int, y: int, w: int, h: int, value: str, style: str) -> None:
        cell = ET.SubElement(root, "mxCell", id=cid, parent="1", style=style, value=value, vertex="1")
        ET.SubElement(cell, "mxGeometry", x=str(x), y=str(y), width=str(w), height=str(h), **{"as": "geometry"})

    def edge(cid: str, src: str, dst: str, style: str, value: str = "") -> None:
        attrs = {"id": cid, "edge": "1", "parent": "1", "source": src, "target": dst, "style": style}
        if value:
            attrs["value"] = value
        cell = ET.SubElement(root, "mxCell", **attrs)
        ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})

    base = "rounded=1;whiteSpace=wrap;html=1;fontFamily=Calibri;"
    hdr_style = "text;html=1;fontFamily=Calibri;fontSize=12;fontStyle=1;fontColor=#1F5FBF;align=left;verticalAlign=middle;"
    edge_blue = "edgeStyle=orthogonalEdgeStyle;rounded=1;strokeColor=#1F5FBF;strokeWidth=1.5;endArrow=blockThin;endFill=1;fontFamily=Calibri;fontSize=11;fontColor=#5B6B7F;"
    edge_bound = "edgeStyle=orthogonalEdgeStyle;rounded=1;strokeColor=#B54708;strokeWidth=1.5;dashed=1;endArrow=blockThin;endFill=1;fontFamily=Calibri;fontSize=11;fontColor=#B54708;"

    title = f"Case Drill · Day {_e(session.get('day_number'))} · {_e(session.get('domain_label'))} · Phase {_e(session.get('phase'))} {_e(ph['name'])}"
    vertex("title", 40, 18, 810, 30, title,
           "text;html=1;fontFamily=Calibri;fontSize=21;fontStyle=1;fontColor=#0B2545;align=left;verticalAlign=middle;")
    sub = "Problem-space map (as-is): grasp where data breaks, what hurts and who decides before framing your call."
    if session.get("brief"):
        sub += f" Targeting: {_e(session['brief'])}"
    vertex("subtitle", 40, 48, 810, 26, sub,
           "text;html=1;fontFamily=Calibri;fontSize=13;fontColor=#5B6B7F;align=left;verticalAlign=middle;")

    carry_html = f"<b>CARRY TODAY:</b> {_e(fix)}"
    if focus:
        carry_html += f"<br><b>WEEK FOCUS:</b> {_e(focus)}"
    vertex("carry", 870, 18, 530, 62, carry_html,
           base + "fontSize=12;fontColor=#0B2545;fillColor=#DCE7F7;strokeColor=#1F5FBF;strokeWidth=1.5;align=left;verticalAlign=middle;spacingLeft=12;spacingRight=12;")

    # Lane 1: Data reality & domain metrics
    vertex("lane_data", 40, 96, 360, 24, "1 · DATA REALITY &amp; MESSINESS", hdr_style)
    clauses = _data_clauses(c.get("data_reality"))
    n_cl = len(clauses)
    total_h, gap = 380, 16
    box_h = min(180, (total_h - gap * (n_cl - 1)) // n_cl)
    for idx, clause in enumerate(clauses, 1):
        cy = 128 + (idx - 1) * (box_h + gap)
        messy = _is_messy(clause)
        tag = "DATA GAP / FRICTION" if messy else f"DATA INPUT {idx}"
        fill = "#FFF8EB" if messy else "#F1F6FD"
        stroke = "#B54708;dashed=1;" if messy else "#1F5FBF;"
        vertex(f"data_{idx}", 40, cy, 360, box_h,
               f"<b>{tag}</b><br>{_e(clause)}",
               base + f"fontSize=13;fontColor=#0B2545;fillColor={fill};strokeColor={stroke}strokeWidth=1.5;align=left;verticalAlign=middle;spacingLeft=12;spacingRight=12;")

    if story_mode:
        metrics_html = ("<b>ANONYMIZATION GUARDRAIL</b><br>"
                        "Name no real client or employer on camera, and alter any identifying figure.")
    elif metrics:
        metrics_html = f"<b>SPEAK IN DOMAIN METRICS</b><br>{_e(' · '.join(metrics))}"
    else:
        metrics_html = "<b>SPEAK IN CONCRETE METRICS</b><br>Baseline, target, time window and cost to serve."
    vertex("metrics", 40, 532, 360, 118, metrics_html,
           base + "fontSize=13;fontColor=#0B2545;fillColor=#F1F6FD;strokeColor=#8A98A9;dashed=1;strokeWidth=1.2;align=left;verticalAlign=middle;spacingLeft=12;spacingRight=12;")

    # Lane 2: Company, current broken state & hard constraint
    vertex("lane_problem", 450, 96, 440, 24, "2 · CURRENT STATE &amp; BUSINESS PAIN", hdr_style)
    comp_title = f"<b>{_e(c.get('company'))}</b> (your project, anonymized)" if story_mode else f"<b>{_e(c.get('company'))}</b> (fictional)"
    vertex("company", 450, 128, 440, 96,
           f"{comp_title}<br>{_e(c.get('company_profile'))}",
           base + "fontSize=13;fontColor=#FFFFFF;fillColor=#0B2545;strokeColor=none;align=left;verticalAlign=middle;spacingLeft=14;spacingRight=14;")
    sit_label = "YOUR STORY BRIEF" if story_mode else "WHAT IS BROKEN TODAY"
    vertex("situation", 450, 244, 440, 214,
           f"<b>{sit_label}</b><br><br>{_e(c.get('situation'))}",
           base + "fontSize=14;fontColor=#0B2545;fillColor=#FFFFFF;strokeColor=#1F5FBF;strokeWidth=2;align=left;verticalAlign=middle;spacingLeft=14;spacingRight=14;")
    ckind = str(c.get("constraint_kind") or "constraint").upper()
    vertex("constraint", 450, 478, 440, 172,
           f"<b>HARD CONSTRAINT · {_e(ckind)}</b><br><br>{_e(c.get('constraint'))}",
           base + "fontSize=13;fontColor=#0B2545;fillColor=#FEF3EB;strokeColor=#B54708;strokeWidth=1.5;align=left;verticalAlign=middle;spacingLeft=14;spacingRight=14;")

    # Lane 3: Listener, the ask & blank Your Call canvas
    vertex("lane_call", 940, 96, 460, 24, "3 · WHO DECIDES &amp; YOUR CALL", hdr_style)
    vertex("listener", 940, 128, 460, 96,
           f"<b>LISTENER: {_e(role)}</b><br>Goal right now: {_e(cares)}",
           base + "fontSize=13;fontColor=#0B2545;fillColor=#DCE7F7;strokeColor=#1F5FBF;strokeWidth=1.5;align=left;verticalAlign=middle;spacingLeft=14;spacingRight=14;")
    vertex("ask", 940, 244, 460, 96,
           f"<b>THE ASK</b><br>{_e(c.get('ask'))}",
           base + "fontSize=13;fontColor=#FFFFFF;fillColor=#1F5FBF;strokeColor=none;align=left;verticalAlign=middle;spacingLeft=14;spacingRight=14;")

    vertex("your_call", 940, 360, 460, 450,
           "<b>YOUR CALL — DOUBLE-CLICK TO JOT KEYWORDS (NEVER A SCRIPT)</b>",
           base + "fontSize=12;fontColor=#1F5FBF;fillColor=#F8FBFF;strokeColor=#1F5FBF;dashed=1;strokeWidth=1.5;align=left;verticalAlign=top;spacingTop=10;spacingLeft=14;spacingRight=14;")
    call_cards = (
        ("call_headline", 400, 68, "1-2 · Hook &amp; Headline (by 0:20)", "[ tension + recommendation + outcome ]"),
        ("call_clarity", 476, 72, "3-4 · Clarity &amp; Alignment", "[ decision behind it · 1 metric · sponsor vs skeptic ]"),
        ("call_reality", 556, 82, "5 · Reality (System Design)", "[ architecture · evals · top 2 failure modes · cost/tx ]"),
        ("call_execution", 646, 82, "6 · Execution (Product &amp; Value Math)", "[ 6-week slice · baseline -&gt; target -&gt; value vs cost ]"),
        ("call_open_loop", 736, 62, "7 · Open Loop", f"[ real choice to hand back to {_e(role)} ]"),
    )
    for cid, cy, ch, head, prompt in call_cards:
        vertex(cid, 956, cy, 428, ch, f"<b>{head}</b><br>{prompt}",
               base + "fontSize=12;fontColor=#0B2545;fillColor=#FFFFFF;strokeColor=#DCE7F7;strokeWidth=1.2;align=left;verticalAlign=middle;spacingLeft=10;spacingRight=10;")

    # Footer: time box and anti-parroting reminder
    vertex("guardrail", 40, 670, 850, 140,
           f"<b>ON CAMERA</b> · {_e(_box_text(session))}<br>"
           "• Three follow-ups (listener, technical skeptic, people/domain) stay hidden until their slides.<br>"
           "• Do not read these problem boxes back to the room: reframe the decision, name messy-data guardrails and state the value math out loud.",
           base + "fontSize=12;fontColor=#0B2545;fillColor=#F1F6FD;strokeColor=#DCE7F7;strokeWidth=1.2;align=left;verticalAlign=middle;spacingLeft=14;spacingRight=14;")

    # Edges connecting the problem space
    for idx in range(1, n_cl + 1):
        edge(f"edge_data_{idx}", f"data_{idx}", "situation",
             edge_blue + "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    edge("edge_company", "company", "situation",
         edge_blue + "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;")
    edge("edge_constraint_problem", "constraint", "situation",
         edge_bound + "exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;", "bounds")
    edge("edge_problem_ask", "situation", "ask",
         edge_blue + "exitX=1;exitY=0.35;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    edge("edge_listener_ask", "listener", "ask",
         edge_blue + "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;")
    edge("edge_ask_call", "ask", "your_call",
         edge_blue + "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;")
    edge("edge_constraint_call", "constraint", "your_call",
         edge_bound + "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.45;entryDx=0;entryDy=0;", "must respect")

    _indent_xml(mxfile)
    return ET.tostring(mxfile, encoding="unicode") + "\n"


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
    metrics = (domains().get(session.get("domain") or "") or {}).get("metrics") or []
    fix = _carry_fix(session)
    focus = f'<div class="card"><b>This week\'s focus:</b> {_e(session["focus"])}</div>' if session.get("focus") else ""
    box = _box_text(session)
    diag_name = f"{session['date']}_Case_problem.drawio"
    map_box = ""
    if _cold_hidden(session):
        brief = ('<div class="card cold"><b>Cold case.</b> The brief appears on its slide, on camera, with two '
                 'minutes to prepare. Warm up with the spine below; nothing to read until then.</div>')
    elif is_story(session):
        brief = (f'<div class="card"><div class="label">Your story</div><p class="big">{_e(c.get("situation"))}</p>'
                 f'<p>{_e(c.get("data_reality"))}</p><p><b>Constraint:</b> {_e(c.get("constraint"))}</p>'
                 f'<p><b>Listener:</b> {_e(lst.get("role"))}. Their goal: {_e(lst.get("cares"))}.</p></div>')
        map_box = (f'<div class="card map"><b>Problem-space map (draw.io):</b> '
                   f'<a href="{_e(diag_name)}">{_e(diag_name)}</a>'
                   '<div class="hint">Open in draw.io or VS Code (<code>fde-coach case prep --diagram</code>) '
                   'to map your context, constraint and blank <i>Your Call</i> beats before speaking.</div></div>')
    else:
        brief = (
            f'<div class="card"><div class="label">The company (fictional)</div>'
            f'<p class="big"><b>{_e(c.get("company"))}</b>: {_e(c.get("company_profile"))}</p>'
            f'<p><b>Situation.</b> {_e(c.get("situation"))}</p>'
            f'<p><b>Data reality.</b> {_e(c.get("data_reality"))}</p>'
            f'<p><b>Hard constraint ({_e(c.get("constraint_kind"))}).</b> {_e(c.get("constraint"))}</p>'
            f'<p><b>Listener.</b> {_e(lst.get("role"))}. Their goal: {_e(lst.get("cares"))}.</p>'
            f'<p class="ask"><b>The ask.</b> {_e(c.get("ask"))}</p></div>'
            + (f'<p class="hint">Speak in the domain\'s own metrics: {_e(", ".join(metrics))}.</p>' if metrics else ""))
        map_box = (f'<div class="card map"><b>Problem-space map (draw.io):</b> '
                   f'<a href="{_e(diag_name)}">{_e(diag_name)}</a>'
                   '<div class="hint">Open in draw.io or VS Code (<code>fde-coach case prep --diagram</code>) '
                   'to see the messy data, broken workflow, hard constraint and blank <i>Your Call</i> canvas '
                   'at a glance before you speak.</div></div>')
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
  .big {{ font-size: 20px; }} .ask {{ font-size: 19px; }} .cold, .map {{ border-left: 4px solid #1F5FBF; }}
  .map a {{ color: #1F5FBF; font-weight: 600; text-decoration: none; }} .map a:hover {{ text-decoration: underline; }}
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
{brief}{map_box}{brief_note}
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


def write_diagram(paths: Paths, session: Dict[str, Any]) -> Optional[Path]:
    out = diagram_path(paths, session)
    if _cold_hidden(session):
        if out.exists():
            out.unlink()
        return None
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name("." + out.name + ".tmp")
    tmp.write_text(render_diagram(session), encoding="utf-8")
    tmp.replace(out)
    return out


def write(paths: Paths, session: Dict[str, Any]) -> Path:
    out = card_path(paths, session)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name("." + out.name + ".tmp")
    tmp.write_text(render(session), encoding="utf-8")
    tmp.replace(out)
    write_diagram(paths, session)
    return out
