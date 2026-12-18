#!/usr/bin/env python3
"""
GitHub Actions Automated Coaching Runner — CUET PG Agriculture 2027 (SCQP01)
AGRI QUIZ WORLD · By Satyam Sir & Team

Armed for auto-start on 2026-12-20 (Day 1) through 2027-02-15 (Day 58).
Mirrors cloudflare_worker/worker.js 1-to-1 with Telegram 429 flood-wait handling:
  - 100% English in all Telegram group messages, captions, and live polls.
  - Zero Google Drive links in the Telegram group.
  - NO timer / open_period / close_date on Telegram live quizzes (evergreen).
  - < 50 Qs (20/25/30 Qs — Phase 1 & 3): Evergreen Live Polls + Bilingual HTML CBT.
  - >= 50 Qs (100-Q Mega & 75-Q Mocks — Phase 2 & 4): HTML CBT ONLY + English summary.
"""

import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Dict, Optional

START_DATE_IST = "2026-12-20"
TOTAL_DAYS = 58
HTML_ONLY_THRESHOLD = 50
REPO_ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

CRON_TO_SLOT = {
    "30 2 * * *": "0800",
    "30 3 * * *": "0900",
    "30 4 * * *": "1000",
    "30 8 * * *": "1400",
    "30 9 * * *": "1500",
    "30 11 * * *": "1700",
}


def get_ist_now() -> datetime.datetime:
    utc_now = datetime.datetime.now(datetime.timezone.utc)
    return utc_now + datetime.timedelta(hours=5, minutes=30)


def get_day_number(ist_date_str: str) -> int:
    start = datetime.date.fromisoformat(START_DATE_IST)
    cur = datetime.date.fromisoformat(ist_date_str)
    return (cur - start).days + 1


def tg_call(bot_token: str, method: str, payload: Dict[str, Any], retries: int = 4) -> Dict[str, Any]:
    url = f"https://api.telegram.org/bot{bot_token}/{method}"
    data = json.dumps(payload).encode("utf-8")
    for attempt in range(retries):
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json", "User-Agent": UA},
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            if e.code == 429:
                try:
                    retry_after = json.loads(body).get("parameters", {}).get("retry_after", 5)
                except Exception:
                    retry_after = 5
                print(f"[429] Flood wait on {method}, sleeping {retry_after + 1}s...")
                time.sleep(retry_after + 1)
                continue
            if attempt < retries - 1 and e.code >= 500:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"Telegram {method} failed ({e.code}): {body}")
    raise RuntimeError(f"Telegram {method} failed after {retries} retries")


def tg_send_document(
    bot_token: str,
    chat_id: str,
    file_path: Path,
    filename: str,
    caption: str,
    mime: str = "application/pdf",
    retries: int = 3,
) -> Dict[str, Any]:
    url = f"https://api.telegram.org/bot{bot_token}/sendDocument"
    file_bytes = file_path.read_bytes()
    for attempt in range(retries):
        boundary = "----AgriQuizWorld" + uuid.uuid4().hex
        parts = []
        for k, v in [("chat_id", chat_id), ("caption", caption), ("parse_mode", "HTML")]:
            parts.append(
                f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode("utf-8")
            )
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="document"; filename="{filename}"\r\n'
            f"Content-Type: {mime}\r\n\r\n".encode("utf-8")
            + file_bytes
            + b"\r\n"
        )
        parts.append(f"--{boundary}--\r\n".encode("utf-8"))
        body = b"".join(parts)
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Content-Type": f"multipart/form-data; boundary={boundary}",
                "Content-Length": str(len(body)),
                "User-Agent": UA,
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            if e.code == 429:
                try:
                    retry_after = json.loads(err_body).get("parameters", {}).get("retry_after", 5)
                except Exception:
                    retry_after = 5
                time.sleep(retry_after + 1)
                continue
            if attempt < retries - 1 and e.code >= 500:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"sendDocument failed ({e.code}): {err_body}")
    raise RuntimeError("sendDocument failed after retries")


def run_slot(
    day_num: int,
    slot: str,
    bot_token: str,
    chat_id: str,
    dry_run: bool = False,
) -> Dict[str, Any]:
    sched_path = REPO_ROOT / "schedule" / "58_day_master_schedule.json"
    schedule = json.loads(sched_path.read_text(encoding="utf-8"))
    day_obj = next((d for d in schedule["days"] if d["day"] == day_num), None)
    if not day_obj:
        return {"ok": False, "reason": f"Day {day_num} not found"}

    day_tag = f"day{day_num:02d}"

    # 08:00 AM IST — Daily Good Morning & Complete Day Plan
    if slot == "0800":
        text = (
            f"☀️ <b>GOOD MORNING — DAY {day_num} OF {TOTAL_DAYS}</b>\n"
            f"📅 <b>{day_obj['date']} ({day_obj['weekday']})</b> | <b>{day_obj['phase']}</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📋 <b>TODAY'S COACHING SCHEDULE (IST):</b>\n\n"
            f"🕘 <b>09:00 AM:</b> {day_obj['slot_0900']}\n"
            f"🕙 <b>10:00 AM:</b> {day_obj['slot_1000']}\n"
            f"🕑 <b>02:00 PM:</b> {day_obj['slot_1400']}\n"
            f"🕒 <b>03:00 PM:</b> {day_obj['slot_1500']}\n"
            f"🕔 <b>05:00 PM:</b> {day_obj['slot_1700']}\n\n"
            f"🎯 <b>Daily Target:</b> {day_obj['daily_qs']} Exam-Oriented Questions (+4 / -1)\n"
            f"🌾 <b>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</b>"
        )
        if dry_run:
            print(f"[DRY-RUN] Day {day_num} {slot}: Morning Plan ({len(text)} chars) + auto-pin (silent)")
            return {"ok": True, "dry_run": True}
        res = tg_call(
            bot_token,
            "sendMessage",
            {"chat_id": chat_id, "text": text, "parse_mode": "HTML", "disable_web_page_preview": True},
        )
        msg_id = res.get("result", {}).get("message_id")
        if msg_id:
            try:
                tg_call(
                    bot_token,
                    "pinChatMessage",
                    {"chat_id": chat_id, "message_id": msg_id, "disable_notification": True},
                )
                print(f"Pinned Day {day_num} Morning Plan (message_id={msg_id})")
            except Exception as pin_err:
                print(f"Warning: could not pin Morning Plan: {pin_err}")
        return res

    # Phase 1 Study Note PDF slots (Days 1–30: 09:00 AM -> Note 1, 02:00 PM -> Note 2)
    if day_num <= 30 and slot in ("0900", "1400"):
        note_id = day_obj["note_1"] if slot == "0900" else day_obj["note_2"]
        label = day_obj["slot_0900"] if slot == "0900" else day_obj["slot_1400"]
        next_test_time = "10:00 AM" if slot == "0900" else "03:00 PM"
        pdf_path = REPO_ROOT / "content" / "pdfs" / f"{note_id}.pdf"
        if not pdf_path.exists():
            raise FileNotFoundError(f"Missing PDF: {pdf_path}")
        caption = (
            f"📘 <b>DAY {day_num} STUDY NOTE — {note_id}</b>\n"
            f"<b>{label}</b>\n"
            f"⏰ Read carefully! Live Test (20 MCQs + Bilingual HTML Retest) starts at <b>{next_test_time} IST</b>.\n\n"
            f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
        )
        if dry_run:
            print(f"[DRY-RUN] Day {day_num} {slot}: PDF {pdf_path.name} ({pdf_path.stat().st_size} bytes)")
            return {"ok": True, "dry_run": True}
        return tg_send_document(
            bot_token,
            chat_id,
            pdf_path,
            f"{note_id}_CUET_PG_2027_AgriQuizWorld.pdf",
            caption,
            mime="application/pdf",
        )

    # Determine test key by phase & slot
    test_key: Optional[str] = None
    if day_num <= 30:
        test_key = {"1000": "test1", "1500": "test2", "1700": "test3"}.get(slot)
    elif day_num <= 40:
        test_key = {"0900": "mega1", "1400": "mega2"}.get(slot)
    elif day_num <= 50:
        test_key = {"1000": "subj1", "1500": "subj2", "1700": "subj3"}.get(slot)
    else:
        test_key = {"0900": "mock1", "1400": "mock2"}.get(slot)

    if not test_key:
        msg = f"No test configured for Day {day_num} slot {slot} — skipped cleanly."
        print(msg)
        return {"ok": True, "skipped": True, "reason": msg}

    test_json_path = REPO_ROOT / "content" / "tests" / f"{day_tag}_{test_key}.json"
    html_path = REPO_ROOT / "content" / "html" / f"{day_tag}_{test_key}.html"
    if not test_json_path.exists():
        raise FileNotFoundError(f"Missing Test JSON: {test_json_path}")
    if not html_path.exists():
        raise FileNotFoundError(f"Missing HTML CBT: {html_path}")

    test_data = json.loads(test_json_path.read_text(encoding="utf-8"))
    questions = test_data["questions"]
    q_count = len(questions)
    dur_mins = round((test_data.get("duration_seconds") or q_count * 60) / 60)
    scope_info = test_data.get("contents_summary") or day_obj["phase"]

    # >= 50 Qs (100-Q Mega Revision & 75-Q Full-Length Mocks) -> HTML CBT ONLY
    if q_count >= HTML_ONLY_THRESHOLD:
        caption = (
            f"💻 <b>OFFLINE CBT TEST FILE (ENGLISH + HINDI)</b>\n"
            f"<b>{test_data['title']}</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📦 <b>What's Inside This File:</b> {scope_info}\n"
            f"📝 <b>Questions:</b> {q_count} Exam-Grade MCQs | ⏱️ <b>Duration:</b> {dur_mins} Minutes\n"
            f"🎯 <b>Marking Scheme:</b> +4 Correct / -1 Wrong (Official CUET PG Pattern)\n"
            f"🌐 <b>Language:</b> Instant English / Hindi Toggle + Detailed Bilingual Solutions\n\n"
            f"📲 Download and open in any mobile/desktop browser to attempt anytime.\n"
            f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
        )
        if dry_run:
            print(f"[DRY-RUN] Day {day_num} {slot}: HTML-ONLY {html_path.name} ({q_count} Qs)")
            return {"ok": True, "dry_run": True}
        return tg_send_document(
            bot_token,
            chat_id,
            html_path,
            f"{day_tag}_{test_key}_CBT_Bilingual.html",
            caption,
            mime="text/html",
        )

    # < 50 Qs (20/25/30 Qs) -> Evergreen Live Polls (NO timer/expiry) + Bilingual HTML Retest
    if dry_run:
        print(f"[DRY-RUN] Day {day_num} {slot}: LIVE POLLS ({q_count} Qs, no timer) + HTML {html_path.name}")
        return {"ok": True, "dry_run": True}

    tg_call(
        bot_token,
        "sendMessage",
        {
            "chat_id": chat_id,
            "text": (
                f"📝 <b>LIVE QUIZ — DAY {day_num}</b>\n"
                f"<b>{test_data['title']}</b>\n"
                f"Questions: {q_count} | Marking: +4 / -1 | Open Anytime (No Poll Expiry)\n\n"
                f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
            ),
            "parse_mode": "HTML",
        },
    )
    time.sleep(1.5)

    for idx, q in enumerate(questions, 1):
        # Never pass open_period or close_date so late joiners can attempt anytime
        tg_call(
            bot_token,
            "sendPoll",
            {
                "chat_id": chat_id,
                "question": f"Q{idx}/{q_count}. {q['qe']}"[:300],
                "options": [o[:100] for o in q["oe"]],
                "type": "quiz",
                "correct_option_id": q["a"],
                "explanation": (q.get("ee") or "")[:200],
                "is_anonymous": True,
            },
        )
        time.sleep(2.2)

    retest_caption = (
        f"💻 <b>OFFLINE CBT RETEST FILE (ENGLISH + HINDI)</b>\n"
        f"<b>{test_data['title']}</b>\n"
        f"📦 <b>Inside:</b> All {q_count} Questions with Bilingual Toggle &amp; Detailed Solutions\n"
        f"🎯 <b>Marking:</b> +4 / -1 | ⏱️ <b>Timer:</b> {dur_mins} Min (Re-attempt anytime)\n\n"
        f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
    )
    return tg_send_document(
        bot_token,
        chat_id,
        html_path,
        f"{day_tag}_{test_key}_CBT_Bilingual.html",
        retest_caption,
        mime="text/html",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a scheduled CUET PG 2027 Telegram coaching slot.")
    parser.add_argument("--slot", choices=["0800", "0900", "1000", "1400", "1500", "1700"], default="")
    parser.add_argument("--day", type=int, default=0, help="Override day number (1-58). 0 = auto from IST date.")
    parser.add_argument("--dry-run", action="store_true", help="Validate files without sending to Telegram.")
    args = parser.parse_args()

    ist_now = get_ist_now()
    ist_date_str = ist_now.strftime("%Y-%m-%d")
    day_num = args.day if args.day > 0 else get_day_number(ist_date_str)

    slot = args.slot
    if not slot:
        cron_expr = os.environ.get("GITHUB_EVENT_SCHEDULE", "").strip()
        slot = CRON_TO_SLOT.get(cron_expr, "")
    if not slot:
        print(f"No slot provided and GITHUB_EVENT_SCHEDULE='{os.environ.get('GITHUB_EVENT_SCHEDULE', '')}' not mapped.")
        return 1

    print(f"IST Time: {ist_now.strftime('%Y-%m-%d %H:%M IST')} | Computed Day: {day_num} | Slot: {slot}")

    if day_num < 1 or day_num > TOTAL_DAYS:
        print(f"Standby: Day {day_num} is outside active window (1..{TOTAL_DAYS}, starts {START_DATE_IST}). Exiting cleanly.")
        return 0

    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip() or "-1005959687107"
    if not args.dry_run and not bot_token:
        print("ERROR: TELEGRAM_BOT_TOKEN secret is not set!", file=sys.stderr)
        return 1

    res = run_slot(day_num, slot, bot_token, chat_id, dry_run=args.dry_run)
    print("Result:", json.dumps(res, ensure_ascii=False)[:400])
    return 0


if __name__ == "__main__":
    sys.exit(main())
