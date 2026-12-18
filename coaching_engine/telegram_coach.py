#!/usr/bin/env python3
"""
Telegram Coaching Delivery Engine for CUET PG Agriculture 2027 (SCQP01).
Rules enforced:
- 100% English in all Telegram group messages, PDF captions, and live quizzes.
- Zero Google Drive links in the Telegram group (direct PDF & HTML file uploads only).
- Branding: AGRI QUIZ WORLD · By Satyam Sir & Team.
"""

import json
import os
import time
import uuid
import urllib.request
import urllib.error
from typing import List, Dict, Any

UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"


class TelegramCoach:
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = str(chat_id)

    def _post_json(self, method: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        url = f"https://api.telegram.org/bot{self.bot_token}/{method}"
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url, data=data, headers={"Content-Type": "application/json", "User-Agent": UA}
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def send_message(self, text: str, parse_mode: str = "HTML") -> Dict[str, Any]:
        return self._post_json("sendMessage", {
            "chat_id": self.chat_id,
            "text": text,
            "parse_mode": parse_mode,
            "disable_web_page_preview": True,
        })

    def send_document(self, file_path: str, filename: str, caption: str, mime: str = "application/pdf") -> Dict[str, Any]:
        url = f"https://api.telegram.org/bot{self.bot_token}/sendDocument"
        boundary = "----AgriQuizWorld" + uuid.uuid4().hex
        parts = []
        for k, v in [("chat_id", self.chat_id), ("caption", caption), ("parse_mode", "HTML")]:
            parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode("utf-8"))
        with open(file_path, "rb") as f:
            file_bytes = f.read()
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="document"; filename="{filename}"\r\n'
            f"Content-Type: {mime}\r\n\r\n".encode("utf-8") + file_bytes + b"\r\n"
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
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def send_live_quiz(self, title: str, questions: List[Dict[str, Any]], delay_sec: float = 2.0) -> None:
        self.send_message(
            f"📝 <b>LIVE TEST STARTING NOW</b>\n"
            f"<b>{title}</b>\n"
            f"Questions: {len(questions)} | Marking: +4 / -1\n\n"
            f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
        )
        time.sleep(1.5)
        for idx, q in enumerate(questions, 1):
            q_text = f"Q{idx}/{len(questions)}. {q['qe']}"[:300]
            opts = [o[:100] for o in q["oe"]]
            exp = (q.get("ee") or "")[:200]
            self._post_json("sendPoll", {
                "chat_id": self.chat_id,
                "question": q_text,
                "options": opts,
                "type": "quiz",
                "correct_option_id": q["a"],
                "explanation": exp,
                "is_anonymous": True,
            })
            time.sleep(delay_sec)

    def send_html_retest(self, html_path: str, filename: str, title: str, q_count: int) -> Dict[str, Any]:
        caption = (
            f"💻 <b>OFFLINE CBT RETEST FILE (ENGLISH + HINDI)</b>\n"
            f"<b>{title}</b>\n"
            f"Questions: {q_count} | Official CUET PG Marking: +4 / -1\n"
            f"Tap to download and open in any browser to re-attempt anytime.\n\n"
            f"🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>"
        )
        return self.send_document(html_path, filename, caption, mime="text/html")
