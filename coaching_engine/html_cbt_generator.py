#!/usr/bin/env python3
"""
Reusable Bilingual (English + Hindi) Offline HTML CBT Test Generator
for CUET PG Agriculture 2027 (SCQP01) — AGRI QUIZ WORLD · By Satyam Sir & Team.

Matches the exact AGRI QUIZ WORLD CBT UI:
- Royal-blue sticky header (#0b3d91 -> #1257c4)
- Live countdown timer (red under 60s, auto-submit at 0)
- Instant EN / हिंदी language toggle
- Question Palette (Not Visited / Answered / Marked / Answered+Marked)
- Clear Response, Mark for Review & Next, Previous, Save & Next
- CUET PG official +4 / -1 scoring + Accuracy % + Bilingual Answer Review
"""

import json
import os
from typing import Dict, List, Any


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>__PAGE_TITLE__</title>
<style>
  :root {
    --blue1: #0b3d91;
    --blue2: #1257c4;
    --bg: #f3f5fa;
    --card: #ffffff;
    --text: #111827;
    --muted: #64748b;
    --border: #e2e8f0;
    --not-visited: #e6e9f0;
    --answered: #16a34a;
    --marked: #d97706;
    --ans-marked: #7c3aed;
    --danger: #dc2626;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Devanagari", Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.5;
    padding-bottom: 84px;
  }
  .topbar {
    position: sticky; top: 0; z-index: 50;
    background: linear-gradient(135deg, var(--blue1), var(--blue2));
    color: #fff;
    padding: 10px 14px;
    box-shadow: 0 2px 10px rgba(11, 61, 145, 0.25);
  }
  .topbar-row {
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    max-width: 1120px; margin: 0 auto;
  }
  .brand { font-size: 11px; letter-spacing: 0.7px; font-weight: 700; opacity: 0.9; text-transform: uppercase; }
  .test-title { font-size: 15px; font-weight: 700; margin-top: 2px; }
  .controls { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
  .timer {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28);
    padding: 5px 10px; border-radius: 8px; font-weight: 700; font-size: 14px;
    font-variant-numeric: tabular-nums;
  }
  .timer.low { background: #dc2626; border-color: #fca5a5; animation: pulse 1s infinite; }
  @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.72} }
  .lang-btn {
    background: #fff; color: var(--blue1); border: none; border-radius: 8px;
    padding: 6px 11px; font-weight: 700; font-size: 13px; cursor: pointer;
  }
  .pal-toggle {
    background: rgba(255,255,255,0.18); color: #fff; border: 1px solid rgba(255,255,255,0.3);
    border-radius: 8px; padding: 6px 10px; font-weight: 600; font-size: 12px; cursor: pointer;
  }
  .wrap {
    max-width: 1120px; margin: 14px auto; padding: 0 12px;
    display: grid; grid-template-columns: 1fr 290px; gap: 14px;
  }
  @media (max-width: 860px) {
    .wrap { grid-template-columns: 1fr; }
    .palette-card { display: none; }
    .palette-card.open { display: block; }
  }
  .card {
    background: var(--card); border: 1px solid var(--border);
    border-radius: 12px; padding: 16px; box-shadow: 0 1px 4px rgba(15,23,42,0.05);
  }
  .q-meta {
    display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px;
    padding-bottom: 10px; margin-bottom: 12px; border-bottom: 1px solid var(--border);
  }
  .q-num { font-size: 15px; font-weight: 800; color: var(--blue1); }
  .marking {
    font-size: 12px; font-weight: 700; background: #eff6ff; color: var(--blue1);
    padding: 3px 9px; border-radius: 999px;
  }
  .q-text { font-size: 16px; margin-bottom: 16px; white-space: pre-line; }
  .options { display: flex; flex-direction: column; gap: 10px; }
  .opt {
    display: flex; align-items: flex-start; gap: 10px;
    border: 1.5px solid var(--border); border-radius: 10px;
    padding: 11px 13px; cursor: pointer; background: #fff; transition: all .15s;
  }
  .opt:hover { border-color: var(--blue2); background: #f8fbff; }
  .opt.selected { border-color: var(--blue2); background: #eaf2ff; box-shadow: 0 0 0 1px var(--blue2); }
  .opt-badge {
    width: 26px; height: 26px; border-radius: 50%; flex-shrink: 0;
    display: flex; align-items: center; justify-content: center;
    font-weight: 700; font-size: 13px; background: #eef2f7; color: var(--blue1);
  }
  .opt.selected .opt-badge { background: var(--blue2); color: #fff; }
  .opt-label { font-size: 15px; padding-top: 2px; }
  .actions {
    display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px;
    padding-top: 14px; border-top: 1px solid var(--border);
  }
  .btn {
    border: none; border-radius: 8px; padding: 9px 13px; font-weight: 700;
    font-size: 13px; cursor: pointer; transition: opacity .15s;
  }
  .btn:hover { opacity: 0.92; }
  .btn-gray { background: #e2e8f0; color: #1e293b; }
  .btn-amber { background: #fef3c7; color: #92400e; border: 1px solid #f59e0b; }
  .btn-blue { background: var(--blue2); color: #fff; margin-left: auto; }
  .btn-green { background: #16a34a; color: #fff; }
  .pal-title { font-size: 14px; font-weight: 800; color: var(--blue1); margin-bottom: 10px; }
  .legend { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; font-size: 11.5px; margin-bottom: 12px; color: var(--muted); }
  .leg-item { display: flex; align-items: center; gap: 6px; }
  .dot { width: 12px; height: 12px; border-radius: 3px; flex-shrink: 0; }
  .pal-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; }
  .pbtn {
    height: 34px; border-radius: 7px; border: 1.5px solid transparent;
    font-weight: 700; font-size: 13px; cursor: pointer;
    background: var(--not-visited); color: #334155;
  }
  .pbtn.cur { border-color: var(--blue1); box-shadow: 0 0 0 2px rgba(18,87,196,0.22); }
  .pbtn.ans { background: var(--answered); color: #fff; }
  .pbtn.mrk { background: var(--marked); color: #fff; }
  .pbtn.amk { background: var(--ans-marked); color: #fff; }
  .bottombar {
    position: fixed; left: 0; right: 0; bottom: 0; z-index: 40;
    background: #fff; border-top: 1px solid var(--border);
    padding: 10px 14px; box-shadow: 0 -2px 10px rgba(15,23,42,0.06);
  }
  .bottom-inner {
    max-width: 1120px; margin: 0 auto;
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
  }
  .stats-mini { font-size: 13px; font-weight: 600; color: #334155; }
  .result-wrap { max-width: 960px; margin: 16px auto; padding: 0 12px; display: none; }
  .score-hero {
    background: linear-gradient(135deg, var(--blue1), var(--blue2));
    color: #fff; border-radius: 14px; padding: 20px; text-align: center; margin-bottom: 16px;
  }
  .score-big { font-size: 36px; font-weight: 900; margin: 6px 0; }
  .score-grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-top: 14px;
  }
  @media (max-width: 600px) { .score-grid { grid-template-columns: repeat(2, 1fr); } }
  .sbox { background: rgba(255,255,255,0.14); border-radius: 10px; padding: 10px; }
  .sbox .sv { font-size: 20px; font-weight: 800; }
  .sbox .sl { font-size: 12px; opacity: 0.9; }
  .rev-card {
    background: #fff; border: 1px solid var(--border); border-radius: 12px;
    padding: 14px; margin-bottom: 12px;
  }
  .rev-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }
  .badge { padding: 3px 9px; border-radius: 999px; font-size: 12px; font-weight: 700; }
  .b-ok { background: #dcfce7; color: #166534; }
  .b-no { background: #fee2e2; color: #991b1b; }
  .b-sk { background: #f1f5f9; color: #475569; }
  .exp-box {
    margin-top: 10px; background: #f8fafc; border-left: 3px solid var(--blue2);
    padding: 10px 12px; border-radius: 6px; font-size: 13.5px; color: #1e293b;
  }
  .mini-lang {
    border: 1px solid var(--border); background: #fff; color: var(--blue1);
    border-radius: 6px; padding: 2px 8px; font-size: 11.5px; font-weight: 700; cursor: pointer;
  }
</style>
</head>
<body>

<header class="topbar">
  <div class="topbar-row">
    <div>
      <div class="brand">AGRI QUIZ WORLD · CUET PG AGRICULTURE 2027 (SCQP01)</div>
      <div class="test-title" id="testTitle"></div>
    </div>
    <div class="controls">
      <div class="timer" id="timer">00:00</div>
      <button class="lang-btn" id="langBtn" onclick="toggleLang()">हिंदी</button>
      <button class="pal-toggle" onclick="togglePalette()">Palette</button>
    </div>
  </div>
</header>

<main class="wrap" id="examView">
  <section class="card">
    <div class="q-meta">
      <div class="q-num" id="qNum">Question 1</div>
      <div class="marking" id="markingBadge">+4 / -1 · CUET PG Pattern</div>
    </div>
    <div class="q-text" id="qText"></div>
    <div class="options" id="optBox"></div>
    <div class="actions">
      <button class="btn btn-gray" onclick="clearResp()">Clear Response</button>
      <button class="btn btn-amber" onclick="markNext()">Mark for Review &amp; Next</button>
      <button class="btn btn-gray" onclick="goPrev()">Previous</button>
      <button class="btn btn-blue" onclick="saveNext()">Save &amp; Next</button>
    </div>
  </section>

  <aside class="card palette-card" id="palCard">
    <div class="pal-title">Question Palette</div>
    <div class="legend">
      <div class="leg-item"><span class="dot" style="background:var(--answered)"></span>Answered</div>
      <div class="leg-item"><span class="dot" style="background:var(--marked)"></span>Marked</div>
      <div class="leg-item"><span class="dot" style="background:var(--ans-marked)"></span>Ans + Marked</div>
      <div class="leg-item"><span class="dot" style="background:var(--not-visited)"></span>Not Visited</div>
    </div>
    <div class="pal-grid" id="palGrid"></div>
  </aside>
</main>

<div class="bottombar" id="bottomBar">
  <div class="bottom-inner">
    <div class="stats-mini" id="statsMini">Answered: 0 / 0</div>
    <button class="btn btn-green" onclick="submitTest(false)">Submit Test</button>
  </div>
</div>

<section class="result-wrap" id="resultView">
  <div class="score-hero">
    <div class="brand">AGRI QUIZ WORLD · BY SATYAM SIR &amp; TEAM</div>
    <h2 id="resTitle" style="margin-top:4px;font-size:19px;"></h2>
    <div class="score-big" id="scoreBig">0 / 0</div>
    <div id="accLine" style="font-size:14px;opacity:0.95;"></div>
    <div class="score-grid">
      <div class="sbox"><div class="sv" id="rCorrect">0</div><div class="sl">Correct (+4)</div></div>
      <div class="sbox"><div class="sv" id="rWrong">0</div><div class="sl">Wrong (-1)</div></div>
      <div class="sbox"><div class="sv" id="rSkip">0</div><div class="sl">Unattempted (0)</div></div>
      <div class="sbox"><div class="sv" id="rAcc">0%</div><div class="sl">Accuracy</div></div>
    </div>
    <div style="margin-top:14px;">
      <button class="lang-btn" onclick="location.reload()">Retake Test</button>
    </div>
  </div>
  <div id="reviewList"></div>
</section>

<script>
const META = __META_JSON__;
const DATA = __DATA_JSON__;

let cur = 0;
let lang = "en";
let ans = new Array(DATA.length).fill(null);
let marked = new Array(DATA.length).fill(false);
let rem = META.dur;
let submitted = false;
let timerHandle = null;

document.getElementById("testTitle").textContent = META.title;
document.getElementById("markingBadge").textContent = `+${META.pos} / -${META.neg} · Max ${DATA.length * META.pos} Marks`;

function fmtTime(s) {
  const m = Math.floor(s / 60);
  const sec = s % 60;
  return `${String(m).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
}

function startTimer() {
  const el = document.getElementById("timer");
  el.textContent = fmtTime(rem);
  timerHandle = setInterval(() => {
    if (submitted) return;
    rem--;
    el.textContent = fmtTime(Math.max(rem, 0));
    if (rem <= 60) el.classList.add("low");
    if (rem <= 0) {
      clearInterval(timerHandle);
      submitTest(true);
    }
  }, 1000);
}

function toggleLang() {
  lang = lang === "en" ? "hi" : "en";
  document.getElementById("langBtn").textContent = lang === "en" ? "हिंदी" : "EN";
  renderQ();
}

function togglePalette() {
  document.getElementById("palCard").classList.toggle("open");
}

function renderPalette() {
  const g = document.getElementById("palGrid");
  g.innerHTML = "";
  let answeredCount = 0;
  DATA.forEach((_, i) => {
    const b = document.createElement("button");
    b.className = "pbtn";
    if (i === cur) b.classList.add("cur");
    if (ans[i] !== null && marked[i]) { b.classList.add("amk"); answeredCount++; }
    else if (ans[i] !== null) { b.classList.add("ans"); answeredCount++; }
    else if (marked[i]) b.classList.add("mrk");
    b.textContent = i + 1;
    b.onclick = () => { cur = i; renderQ(); };
    g.appendChild(b);
  });
  document.getElementById("statsMini").textContent = `Answered: ${answeredCount} / ${DATA.length}`;
}

function renderQ() {
  const q = DATA[cur];
  document.getElementById("qNum").textContent = `Question ${cur + 1} of ${DATA.length}`;
  document.getElementById("qText").innerHTML = lang === "en" ? q.qe : q.qh;
  const opts = lang === "en" ? q.oe : q.oh;
  const letters = ["A", "B", "C", "D"];
  const box = document.getElementById("optBox");
  box.innerHTML = "";
  opts.forEach((txt, idx) => {
    const div = document.createElement("div");
    div.className = "opt" + (ans[cur] === idx ? " selected" : "");
    div.onclick = () => { ans[cur] = idx; renderQ(); };
    div.innerHTML = `<div class="opt-badge">${letters[idx]}</div><div class="opt-label">${txt}</div>`;
    box.appendChild(div);
  });
  renderPalette();
}

function clearResp() { ans[cur] = null; marked[cur] = false; renderQ(); }
function markNext() { marked[cur] = true; if (cur < DATA.length - 1) cur++; renderQ(); }
function goPrev() { if (cur > 0) { cur--; renderQ(); } }
function saveNext() { if (cur < DATA.length - 1) { cur++; renderQ(); } else { renderPalette(); } }

function submitTest(auto) {
  if (!auto && !confirm("Submit test and view your CUET PG scorecard & bilingual explanations?")) return;
  submitted = true;
  clearInterval(timerHandle);
  document.getElementById("examView").style.display = "none";
  document.getElementById("bottomBar").style.display = "none";
  document.getElementById("resultView").style.display = "block";

  let correct = 0, wrong = 0, skip = 0;
  DATA.forEach((q, i) => {
    if (ans[i] === null) skip++;
    else if (ans[i] === q.a) correct++;
    else wrong++;
  });
  const score = correct * META.pos - wrong * META.neg;
  const maxScore = DATA.length * META.pos;
  const attempted = correct + wrong;
  const acc = attempted ? Math.round((correct / attempted) * 100) : 0;

  document.getElementById("resTitle").textContent = META.title;
  document.getElementById("scoreBig").textContent = `${score} / ${maxScore}`;
  document.getElementById("accLine").textContent = `Attempted: ${attempted}/${DATA.length} · Marking: +${META.pos} / -${META.neg}`;
  document.getElementById("rCorrect").textContent = correct;
  document.getElementById("rWrong").textContent = wrong;
  document.getElementById("rSkip").textContent = skip;
  document.getElementById("rAcc").textContent = acc + "%";

  const letters = ["A", "B", "C", "D"];
  const list = document.getElementById("reviewList");
  list.innerHTML = "";
  DATA.forEach((q, i) => {
    const isOk = ans[i] === q.a;
    const isSk = ans[i] === null;
    const cls = isSk ? "b-sk" : (isOk ? "b-ok" : "b-no");
    const lbl = isSk ? "Unattempted (0)" : (isOk ? `Correct (+${META.pos})` : `Wrong (-${META.neg})`);
    const card = document.createElement("div");
    card.className = "rev-card";
    card.innerHTML = `
      <div class="rev-head">
        <strong>Q${i + 1}.</strong>
        <div style="display:flex;gap:6px;align-items:center;">
          <button class="mini-lang" onclick="toggleRevLang(${i}, this)">हिं</button>
          <span class="badge ${cls}">${lbl}</span>
        </div>
      </div>
      <div id="rq_${i}" style="font-weight:600;margin-bottom:6px;">${q.qe}</div>
      <div id="ro_${i}" style="font-size:13.5px;color:#334155;">
        Your Answer: <b>${isSk ? "None" : letters[ans[i]] + ") " + q.oe[ans[i]]}</b><br>
        Correct Answer: <b style="color:#166534;">${letters[q.a]}) ${q.oe[q.a]}</b>
      </div>
      <div class="exp-box" id="re_${i}"><b>Explanation:</b> ${q.ee}</div>
    `;
    list.appendChild(card);
  });
  window.scrollTo({ top: 0, behavior: "smooth" });
}

const revLangState = {};
function toggleRevLang(i, btn) {
  const toHi = revLangState[i] !== "hi";
  revLangState[i] = toHi ? "hi" : "en";
  btn.textContent = toHi ? "EN" : "हिं";
  const q = DATA[i];
  const letters = ["A", "B", "C", "D"];
  const isSk = ans[i] === null;
  document.getElementById(`rq_${i}`).innerHTML = toHi ? q.qh : q.qe;
  const opts = toHi ? q.oh : q.oe;
  document.getElementById(`ro_${i}`).innerHTML =
    `${toHi ? "आपका उत्तर" : "Your Answer"}: <b>${isSk ? (toHi ? "छोड़ा गया" : "None") : letters[ans[i]] + ") " + opts[ans[i]]}</b><br>` +
    `${toHi ? "सही उत्तर" : "Correct Answer"}: <b style="color:#166534;">${letters[q.a]}) ${opts[q.a]}</b>`;
  document.getElementById(`re_${i}`).innerHTML = `<b>${toHi ? "व्याख्या" : "Explanation"}:</b> ${toHi ? q.eh : q.ee}`;
}

renderQ();
startTimer();
</script>
</body>
</html>
"""


def generate_bilingual_cbt_html(
    title: str,
    questions: List[Dict[str, Any]],
    duration_seconds: int,
    output_path: str,
    pos_marks: int = 4,
    neg_marks: int = 1,
) -> str:
    """
    Generate a self-contained offline Bilingual (EN + Hindi) HTML CBT Retest file.
    Each question dict must contain:
      qe, qh, oe (list of 4), oh (list of 4), a (0..3), ee, eh
    """
    meta = {
        "title": title,
        "nA": len(questions),
        "nB": 0,
        "dur": duration_seconds,
        "pos": pos_marks,
        "neg": neg_marks,
    }
    normalized = []
    for q in questions:
        assert len(q["oe"]) == 4 and len(q["oh"]) == 4, f"Each question must have 4 EN and 4 HI options: {q}"
        assert q["a"] in (0, 1, 2, 3), f"Invalid answer index: {q['a']}"
        normalized.append({
            "s": q.get("s", "A"),
            "qe": q["qe"],
            "qh": q["qh"],
            "oe": q["oe"],
            "oh": q["oh"],
            "a": q["a"],
            "ee": q["ee"],
            "eh": q["eh"],
        })

    html = (
        HTML_TEMPLATE
        .replace("__PAGE_TITLE__", f"{title} | AGRI QUIZ WORLD")
        .replace("__META_JSON__", json.dumps(meta, ensure_ascii=False))
        .replace("__DATA_JSON__", json.dumps(normalized, ensure_ascii=False))
    )
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
    return output_path
