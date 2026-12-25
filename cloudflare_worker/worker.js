/**
 * Cloudflare Worker — CUET PG Agriculture 2027 (SCQP01) 58-Day Automated Coaching Engine
 * AGRI QUIZ WORLD · By Satyam Sir & Team
 *
 * Armed for auto-start on 2026-12-20 (Day 1) through 2027-02-15 (Day 58).
 * Cron Triggers (IST -> UTC):
 *   08:00 AM IST -> 30 2 * * *  (Good Morning + Full Day Plan)
 *   09:00 AM IST -> 30 3 * * *  (Note 1 PDF / Phase 2 Mega Set A HTML / Phase 4 Mock #1 HTML)
 *   10:00 AM IST -> 30 4 * * *  (Live Test 1 + Bilingual HTML Retest)
 *   02:00 PM IST -> 30 8 * * *  (Note 2 PDF / Phase 2 Mega Set B HTML / Phase 4 Mock #2 HTML)
 *   03:00 PM IST -> 30 9 * * *  (Live Test 2 + Bilingual HTML Retest)
 *   05:00 PM IST -> 30 11 * * * (Combined Revision Test 3 + Bilingual HTML Retest)
 *
 * Locked Delivery Rules:
 *   - 100% English in all Telegram group messages, captions, and live polls.
 *   - Zero Google Drive links in the Telegram group.
 *   - NO timer / open_period / close_date on Telegram live quizzes (evergreen polls so late joiners can attempt anytime).
 *   - Tests with < 50 Qs (20/25/30 Qs — Phase 1 & Phase 3): Evergreen Live Telegram Polls + Bilingual (EN+HI) HTML CBT Retest file.
 *   - Tests with >= 50 Qs (75-Q Full-Length Mocks & 100-Q Mega Revision — Phase 2 & Phase 4):
 *       Skip live polls; send ONLY the Bilingual (EN+HI) HTML CBT file with a clear English-only summary caption of what is inside.
 */

const START_DATE_IST = "2026-12-20";
const TOTAL_DAYS = 58;
const REPO_RAW_BASE = "https://raw.githubusercontent.com/agrilearningpoint/CUET-PG-2027/main";
const HTML_ONLY_THRESHOLD = 50;

function getIstDateString(now = new Date()) {
  const istMs = now.getTime() + 5.5 * 60 * 60 * 1000;
  return new Date(istMs).toISOString().slice(0, 10);
}

function getDayNumber(istDateStr) {
  const start = new Date(`${START_DATE_IST}T00:00:00Z`);
  const cur = new Date(`${istDateStr}T00:00:00Z`);
  return Math.floor((cur - start) / (24 * 60 * 60 * 1000)) + 1;
}

async function tgCall(env, method, payload, retries = 4) {
  for (let a = 0; a < retries; a++) {
    const resp = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await resp.json();
    if (resp.status === 429 && data?.parameters?.retry_after) {
      await new Promise((r) => setTimeout(r, (data.parameters.retry_after + 1) * 1000));
      continue;
    }
    return data;
  }
  return { ok: false, error: "Max retries exceeded" };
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

async function fetchJson(url, maxAttempts = 4) {
  let lastErr;
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      const r = await fetch(url, { cf: { cacheTtl: 60 } });
      if (r.ok) return r.json();
      if ((r.status >= 500 || r.status === 429) && attempt < maxAttempts) {
        await new Promise((res) => setTimeout(res, 1000 * Math.pow(2, attempt - 1)));
        continue;
      }
      throw new Error(`HTTP ${r.status} for ${url}`);
    } catch (err) {
      lastErr = err;
      if (attempt < maxAttempts) {
        await new Promise((res) => setTimeout(res, 1000 * Math.pow(2, attempt - 1)));
        continue;
      }
    }
  }
  throw lastErr || new Error(`Fetch failed for ${url}`);
}

function slotFromCron(cron, scheduledTime) {
  const map = {
    "30 2 * * *": "0800",
    "30 3 * * *": "0900",
    "30 4 * * *": "1000",
    "30 8 * * *": "1400",
    "30 9 * * *": "1500",
    "30 11 * * *": "1700",
  };
  if (map[cron]) return map[cron];
  const d = scheduledTime ? new Date(scheduledTime) : new Date();
  const h = d.getUTCHours();
  return { 2: "0800", 3: "0900", 4: "1000", 8: "1400", 9: "1500", 11: "1700" }[h] || null;
}

async function runSlot(env, dayNum, slot) {
  const schedule = await fetchJson(`${REPO_RAW_BASE}/schedule/58_day_master_schedule.json`);
  const dayObj = schedule.days.find((d) => d.day === dayNum);
  if (!dayObj) return { ok: false, reason: `Day ${dayNum} not found` };

  const dayTag = `day${String(dayNum).padStart(2, "0")}`;

  // 08:00 AM IST — Daily Good Morning & Complete Day Plan (English-only)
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
    const res = await tgCall(env, "sendMessage", {
      chat_id: env.TELEGRAM_CHAT_ID,
      text,
      parse_mode: "HTML",
      disable_web_page_preview: true,
    });
    const msgId = res && res.result && res.result.message_id;
    if (msgId) {
      await tgCall(env, "pinChatMessage", {
        chat_id: env.TELEGRAM_CHAT_ID,
        message_id: msgId,
        disable_notification: true,
      });
    }
    return res;
  }

  // Phase 1 Note PDF slots (Days 1–30: 09:00 AM -> Note 1, 02:00 PM -> Note 2)
  if (dayNum <= 30 && (slot === "0900" || slot === "1400")) {
    const noteId = slot === "0900" ? dayObj.note_1 : dayObj.note_2;
    const label = slot === "0900" ? dayObj.slot_0900 : dayObj.slot_1400;
    const nextTestTime = slot === "0900" ? "10:00 AM" : "03:00 PM";
    const pdfUrl = `${REPO_RAW_BASE}/content/pdfs/${noteId}.pdf`;
    const caption =
      `📘 <b>DAY ${dayNum} STUDY NOTE — ${noteId}</b>\n` +
      `<b>${label}</b>\n` +
      `⏰ Read carefully! Live Test (20 MCQs + Bilingual HTML Retest) starts at <b>${nextTestTime} IST</b>.\n\n` +
      (dayObj.youtube_url ? `🎬 <b>Today's Video Class:</b> <a href="${dayObj.youtube_url}">Watch on Agri Learning Point</a>\n\n` : "") +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
    return tgSendFileFromUrl(env, pdfUrl, `${noteId}_CUET_PG_2027_AgriQuizWorld.pdf`, caption, "application/pdf");
  }

  // Determine test key by phase & slot
  let testKey = null;
  if (dayNum <= 30) {
    testKey = { "1000": "test1", "1500": "test2", "1700": "test3" }[slot] || null;
  } else if (dayNum <= 40) {
    // Phase 2: 100-Q Mega Revision Sets (09:00 AM & 02:00 PM — HTML CBT ONLY)
    testKey = { "0900": "mega1", "1400": "mega2" }[slot] || null;
  } else if (dayNum <= 50) {
    // Phase 3: Subject-Wise 30-Q Tests (10:00 AM, 03:00 PM, 05:00 PM — Live Polls + HTML)
    testKey = { "1000": "subj1", "1500": "subj2", "1700": "subj3" }[slot] || null;
  } else {
    // Phase 4: Full-Length 75-Q SCQP01 Mocks (09:00 AM & 02:00 PM — HTML CBT ONLY)
    testKey = { "0900": "mock1", "1400": "mock2" }[slot] || null;
  }
  if (!testKey) return { ok: true, skipped: true, reason: `No test configured for Day ${dayNum} slot ${slot}` };

  const testJsonUrl = `${REPO_RAW_BASE}/content/tests/${dayTag}_${testKey}.json`;
  const htmlUrl = `${REPO_RAW_BASE}/content/html/${dayTag}_${testKey}.html`;
  const testData = await fetchJson(testJsonUrl);
  const qCount = testData.questions.length;
  const durMins = Math.round((testData.duration_seconds || qCount * 60) / 60);
  const scopeInfo = testData.contents_summary || dayObj.phase;

  // Smart Delivery Split:
  // >= 50 Qs (100-Q Mega Revision & 75-Q Full-Length Mocks) -> HTML CBT ONLY with rich English summary caption
  if (qCount >= HTML_ONLY_THRESHOLD) {
    const htmlOnlyCaption =
      `💻 <b>OFFLINE CBT TEST FILE (ENGLISH + HINDI)</b>\n` +
      `<b>${testData.title}</b>\n` +
      `━━━━━━━━━━━━━━━━━━━━━━\n` +
      `📦 <b>What's Inside This File:</b> ${scopeInfo}\n` +
      `📝 <b>Questions:</b> ${qCount} Exam-Grade MCQs | ⏱️ <b>Duration:</b> ${durMins} Minutes\n` +
      `🎯 <b>Marking Scheme:</b> +4 Correct / -1 Wrong (Official CUET PG Pattern)\n` +
      `🌐 <b>Language:</b> Instant English / Hindi Toggle + Detailed Bilingual Solutions\n\n` +
      `📲 Download and open in any mobile/desktop browser to attempt anytime.\n` +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
    return tgSendFileFromUrl(env, htmlUrl, `${dayTag}_${testKey}_CBT_Bilingual.html`, htmlOnlyCaption, "text/html");
  }

  // < 50 Qs (20/25/30 Qs) -> Evergreen Live Telegram Quiz Polls (NO open_period / NO timer) + Bilingual HTML Retest
  await tgCall(env, "sendMessage", {
    chat_id: env.TELEGRAM_CHAT_ID,
    text:
      `📝 <b>LIVE QUIZ — DAY ${dayNum}</b>\n` +
      `<b>${testData.title}</b>\n` +
      `Questions: ${qCount} | Marking: +4 / -1 | Open Anytime (No Poll Expiry)\n\n` +
      `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`,
    parse_mode: "HTML",
  });

  for (let i = 0; i < qCount; i++) {
    const q = testData.questions[i];
    // IMPORTANT: Never pass open_period or close_date so newly joined students can attempt anytime!
    await tgCall(env, "sendPoll", {
      chat_id: env.TELEGRAM_CHAT_ID,
      question: `Q${i + 1}/${qCount}. ${q.qe}`.slice(0, 300),
      options: q.oe.map((o) => o.slice(0, 100)),
      type: "quiz",
      correct_option_id: q.a,
      explanation: (q.ee || "").slice(0, 200),
      is_anonymous: true,
    });
    if (i < qCount - 1) await new Promise((r) => setTimeout(r, 1600));
  }

  const retestCaption =
    `💻 <b>OFFLINE CBT RETEST FILE (ENGLISH + HINDI)</b>\n` +
    `<b>${testData.title}</b>\n` +
    `📦 <b>Inside:</b> All ${qCount} Questions with Bilingual Toggle &amp; Detailed Solutions\n` +
    `🎯 <b>Marking:</b> +4 / -1 | ⏱️ <b>Timer:</b> ${durMins} Min (Re-attempt anytime)\n\n` +
    `🌾 <i>AGRI QUIZ WORLD · By Satyam Sir &amp; Team</i>`;
  return tgSendFileFromUrl(env, htmlUrl, `${dayTag}_${testKey}_CBT_Bilingual.html`, retestCaption, "text/html");
}

export default {
  async scheduled(event, env, ctx) {
    const paused = env.COACH_KV ? await env.COACH_KV.get("PAUSED") : null;
    if (paused === "true") return;

    const istDate = getIstDateString();
    const dayNum = getDayNumber(istDate);
    if (dayNum < 1 || dayNum > TOTAL_DAYS) return;

    const slot = slotFromCron(event.cron, event.scheduledTime);
    if (!slot) return;

    ctx.waitUntil(runSlot(env, dayNum, slot).catch((err) => console.error("CUET Scheduled Slot Error:", err)));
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
        rules: {
          telegram_language: "English only",
          live_poll_expiry: "NONE (evergreen for late joiners)",
          html_only_threshold_qs: HTML_ONLY_THRESHOLD,
          html_format: "Bilingual (English + Hindi) +4/-1",
        },
        state: paused === "true" ? "PAUSED" : dayNum < 1 ? "ARMED_STANDBY" : dayNum <= TOTAL_DAYS ? "ACTIVE" : "COMPLETED",
      });
    }
    if (url.pathname === "/trigger") {
      const expected = env.TRIGGER_KEY || env.CBT_ACCESS_KEY || (env.TELEGRAM_BOT_TOKEN || "").slice(-10);
      const k = url.searchParams.get("k") || "";
      if (!expected || k !== expected) return Response.json({ ok: false, error: "Unauthorized" }, { status: 403 });
      const reqDay = parseInt(url.searchParams.get("day") || String(dayNum), 10);
      const reqSlot = url.searchParams.get("slot") || "";
      if (!reqSlot) return Response.json({ ok: false, error: "Missing slot param" }, { status: 400 });
      const result = await runSlot(env, reqDay, reqSlot);
      return Response.json({ ok: true, day: reqDay, slot: reqSlot, result });
    }
    return new Response("AGRI QUIZ WORLD — CUET PG 2027 Coaching Worker is ARMED.", { status: 200 });
  },
};
