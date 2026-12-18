/**
 * Cloudflare Worker — CUET PG Agriculture 2027 (SCQP01) 58-Day Automated Coaching Engine
 * AGRI QUIZ WORLD · By Satyam Sir & Team
 *
 * Armed for auto-start on 2026-12-20 (Day 1) through 2027-02-15 (Day 58).
 * Cron Triggers (IST -> UTC):
 *   08:00 AM IST -> 30 2 * * *  (Good Morning + Full Day Plan)
 *   09:00 AM IST -> 30 3 * * *  (Note 1 PDF / Phase 2-4 Morning Slot)
 *   10:00 AM IST -> 30 4 * * *  (Live Test 1 + Bilingual HTML Retest)
 *   02:00 PM IST -> 30 8 * * *  (Note 2 PDF / Phase 2-4 Afternoon Slot)
 *   03:00 PM IST -> 30 9 * * *  (Live Test 2 + Bilingual HTML Retest)
 *   05:00 PM IST -> 30 11 * * * (Combined Revision Test 3 + Bilingual HTML Retest)
 *
 * Rules:
 *   - 100% English in all Telegram group messages, captions, and live polls.
 *   - Zero Google Drive links in the Telegram group.
 *   - Bilingual (English + Hindi) offline HTML CBT retest files attached after every test.
 */

const START_DATE_IST = "2026-12-20";
const TOTAL_DAYS = 58;
const REPO_RAW_BASE = "https://raw.githubusercontent.com/agrilearningpoint/CUET-PG-2027/main";

function getIstDateString(now = new Date()) {
  const istMs = now.getTime() + 5.5 * 60 * 60 * 1000;
  const d = new Date(istMs);
  return d.toISOString().slice(0, 10);
}

function getDayNumber(istDateStr) {
  const start = new Date(`${START_DATE_IST}T00:00:00Z`);
  const cur = new Date(`${istDateStr}T00:00:00Z`);
  return Math.floor((cur - start) / (24 * 60 * 60 * 1000)) + 1;
}

async function tgCall(env, method, payload) {
  const resp = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return resp.json();
}

async function tgSendFileFromUrl(env, fileUrl, filename, caption, mime = "application/pdf") {
  const fileResp = await fetch(fileUrl);
  if (!fileResp.ok) throw new Error(`Failed to fetch ${fileUrl}: ${fileResp.status}`);
  const blob = await fileResp.blob();
  const form = new FormData();
  form.append("chat_id", env.TELEGRAM_CHAT_ID);
  form.append("caption", caption);
  form.append("parse_mode", "HTML");
  form.append("document", new File([blob], filename, { type: mime }));
  const resp = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendDocument`, {
    method: "POST",
    body: form,
  });
  return resp.json();
}

async function fetchJson(url) {
  const r = await fetch(url, { cf: { cacheTtl: 60 } });
  if (!r.ok) throw new Error(`HTTP ${r.status} for ${url}`);
  return r.json();
}

function slotFromCron(cron) {
  const map = {
    "30 2 * * *": "0800",
    "30 3 * * *": "0900",
    "30 4 * * *": "1000",
    "30 8 * * *": "1400",
    "30 9 * * *": "1500",
    "30 11 * * *": "1700",
  };
  return map[cron] || null;
}

async function runSlot(env, dayNum, slot) {
  const schedule = await fetchJson(`${REPO_RAW_BASE}/schedule/58_day_master_schedule.json`);
  const dayObj = schedule.days.find((d) => d.day === dayNum);
  if (!dayObj) return { ok: false, reason: `Day ${dayNum} not found` };

  const dayTag = `day${String(dayNum).padStart(2, "0")}`;

  if (slot === "0800") {
    const text =
      `☀️ <b>GOOD MORNING — DAY ${dayNum} OF ${TOTAL_DAYS}</b>\n` +
      `📅 <b>${dayObj.date} (${dayObj.weekday})</b> | <b>${dayObj.phase}</b>\n` +
      `━━━━━━━━━━━━━━━━━━━━━━\n` +
      `📋 <b>TODAY'S COACHING SCHEDULE (IST):</b>\n\n` +
      `🕘 <b>09:00 AM:</b> ${dayObj.slot_0900}\n` +
      `🕙 <b>10:00 AM:</b> ${dayObj.slot_1000}\n` +
      `🕑 <b>02:00 PM:</b> ${dayObj.slot_1400}\n` +
      `🕒 <b>03:00 PM:</b> ${dayObj.slot_1500}\n` +
      `🕔 <b>05:00 PM:</b> ${dayObj.slot_1700}\n\n` +
      `🎯 <b>Daily Target:</b> ${dayObj.daily_qs} Exam-Oriented Questions (+4 / -1)\n` +
      `🌾 <b>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</b>`;
    return tgCall(env, "sendMessage", {
      chat_id: env.TELEGRAM_CHAT_ID,
      text,
      parse_mode: "HTML",
      disable_web_page_preview: true,
    });
  }

  // Note PDF slots (Phase 1: 0900 -> note_1, 1400 -> note_2)
  if (dayNum <= 30 && (slot === "0900" || slot === "1400")) {
    const noteId = slot === "0900" ? dayObj.note_1 : dayObj.note_2;
    const label = slot === "0900" ? dayObj.slot_0900 : dayObj.slot_1400;
    const nextTestTime = slot === "0900" ? "10:00 AM" : "03:00 PM";
    const pdfUrl = `${REPO_RAW_BASE}/content/pdfs/${noteId}.pdf`;
    const caption =
      `📘 <b>DAY ${dayNum} STUDY NOTE — ${noteId}</b>\n` +
      `<b>${label}</b>\n` +
      `⏰ Read carefully! Live Test (20 MCQs + Bilingual HTML Retest) starts at <b>${nextTestTime} IST</b>.\n\n` +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
    return tgSendFileFromUrl(env, pdfUrl, `${noteId}_CUET_PG_2027_AgriQuizWorld.pdf`, caption, "application/pdf");
  }

  // Test slots: fetch pre-built day test JSON + upload Bilingual HTML Retest
  const slotKeyMap = { "1000": "test1", "1500": "test2", "1700": "test3", "0900": "set1", "1400": "set2" };
  const testKey = slotKeyMap[slot];
  const testJsonUrl = `${REPO_RAW_BASE}/content/tests/${dayTag}_${testKey}.json`;
  const htmlUrl = `${REPO_RAW_BASE}/content/html/${dayTag}_${testKey}.html`;

  const testData = await fetchJson(testJsonUrl);
  await tgCall(env, "sendMessage", {
    chat_id: env.TELEGRAM_CHAT_ID,
    text:
      `📝 <b>LIVE TEST — DAY ${dayNum}</b>\n` +
      `<b>${testData.title}</b>\n` +
      `Questions: ${testData.questions.length} | Marking: +4 / -1\n\n` +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`,
    parse_mode: "HTML",
  });

  for (let i = 0; i < testData.questions.length; i++) {
    const q = testData.questions[i];
    await tgCall(env, "sendPoll", {
      chat_id: env.TELEGRAM_CHAT_ID,
      question: `Q${i + 1}/${testData.questions.length}. ${q.qe}`.slice(0, 300),
      options: q.oe.map((o) => o.slice(0, 100)),
      type: "quiz",
      correct_option_id: q.a,
      explanation: (q.ee || "").slice(0, 200),
      is_anonymous: true,
    });
  }

  const htmlCaption =
    `💻 <b>OFFLINE CBT RETEST FILE (ENGLISH + HINDI)</b>\n` +
    `<b>${testData.title}</b>\n` +
    `Questions: ${testData.questions.length} | Official CUET PG Marking: +4 / -1\n` +
    `Download and open in any browser to re-attempt anytime.\n\n` +
    `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
  return tgSendFileFromUrl(env, htmlUrl, `${dayTag}_${testKey}_CBT_Bilingual.html`, htmlCaption, "text/html");
}

export default {
  async scheduled(event, env, ctx) {
    const paused = env.COACH_KV ? await env.COACH_KV.get("PAUSED") : null;
    if (paused === "true") return;

    const istDate = getIstDateString();
    const dayNum = getDayNumber(istDate);
    if (dayNum < 1 || dayNum > TOTAL_DAYS) return; // Armed standby before 2026-12-20

    const slot = slotFromCron(event.cron);
    if (!slot) return;

    ctx.waitUntil(runSlot(env, dayNum, slot));
  },

  async fetch(request, env) {
    const url = new URL(request.url);
    const istDate = getIstDateString();
    const dayNum = getDayNumber(istDate);

    if (url.pathname === "/status") {
      const paused = env.COACH_KV ? await env.COACH_KV.get("PAUSED") : "false";
      return Response.json({
        service: "CUET PG Agriculture 2027 — 58-Day Automated Coaching Engine",
        brand: "AGRI QUIZ WORLD · By Satyam Sir & Team",
        start_date_ist: START_DATE_IST,
        today_ist: istDate,
        computed_day: dayNum,
        state: paused === "true" ? "PAUSED" : dayNum < 1 ? "ARMED_STANDBY" : dayNum <= TOTAL_DAYS ? "ACTIVE" : "COMPLETED",
      });
    }
    return new Response("AGRI QUIZ WORLD — CUET PG 2027 Coaching Worker is ARMED.", { status: 200 });
  },
};
