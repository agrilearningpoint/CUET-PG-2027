#!/usr/bin/env python3
"""
Builds the UPGRADED Day 1 (20 Dec 2026) Coaching Package for CUET PG Agriculture 2027 (SCQP01)
calibrated strictly to IBPS AFO 2024-2025 Mains & NTA CUET PG SCQP01 exam rigor:
- Rich, analytical, scenario/statement/application exam stems (no trivial 1-liners)
- Ultra-tight, parallel, equal-length, high-competition distractors (zero length giveaways)
- Balanced A/B/C/D answer distribution
- Verified automatically by mcq_quality_gate.py
"""

import json
import os
import shutil
import sys

REPO = "/working_dir/c_33526198ad4667e6/CUET-PG-2027"
sys.path.insert(0, os.path.join(REPO, "coaching_engine"))
from html_cbt_generator import generate_bilingual_cbt_html
from mcq_quality_gate import audit_mcq_set

OUT_PREVIEW_DIR = "/working_dir/c_33526198ad4667e6/artifacts/file_generation/ttl=63d/output"
TESTS_DIR = os.path.join(REPO, "content", "tests")
HTML_DIR = os.path.join(REPO, "content", "html")
os.makedirs(TESTS_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)
os.makedirs(OUT_PREVIEW_DIR, exist_ok=True)


def q(src, qe, qh, oe, oh, a, ee, eh):
    return {
        "s": "A",
        "source_type": src,
        "qe": qe,
        "qh": qh,
        "oe": oe,
        "oh": oh,
        "a": a,
        "ee": ee,
        "eh": eh,
    }


TEST1_N01 = [
    # 10 PDF-Grounded Exam-Grade Questions (N01: Principles of Agronomy, Tillage & Seedbed Preparation)
    q("PDF",
      "The seminal treatise 'Horse Hoeing Husbandry' (1731), which laid the scientific foundation of inter-row cultivation and coined the term 'weed', was authored by:",
      "प्रसिद्ध ग्रंथ 'हॉर्स होइंग हसबैंड्री' (1731), जिसने अंतर-पंक्ति जुताई की वैज्ञानिक नींव रखी और 'खरपतवार' (Weed) शब्द दिया, के लेखक कौन थे?",
      ["Pietro de' Crescenzi", "Jethro Tull", "Justus von Liebig", "Arthur Young"],
      ["पिएत्रो डी' क्रेसेंज़ी", "जेथ्रो टुल", "जस्टस वॉन लिबिग", "आर्थर यंग"],
      1,
      "Jethro Tull authored 'Horse Hoeing Husbandry' and is the Father of Tillage; Pietro de' Crescenzi is the Father of Agronomy; Liebig is the Father of Agricultural Chemistry.",
      "जेथ्रो टुल ने 'हॉर्स होइंग हसबैंड्री' लिखी और उन्हें जुताई का जनक कहा जाता है; पिएत्रो डी' क्रेसेंज़ी को सस्य विज्ञान का जनक माना जाता है।"),
    q("PDF",
      "According to the CRIDA classification of tillage depth in Indian dryland soils, deep ploughing is specifically defined within which depth range?",
      "भारतीय शुष्क भूमि मृदाओं के लिए CRIDA द्वारा जुताई की गहराई के वर्गीकरण के अनुसार, गहरी जुताई (Deep Ploughing) की सटीक सीमा क्या है?",
      ["5–6 cm", "15–20 cm", "25–30 cm", "35–45 cm"],
      ["5–6 सेमी", "15–20 सेमी", "25–30 सेमी", "35–45 सेमी"],
      2,
      "CRIDA classifies tillage depth as Shallow (5–6 cm), Medium (15–20 cm), and Deep (25–30 cm); depths beyond 35–45 cm correspond to sub-soiling.",
      "CRIDA वर्गीकरण: उथली (5–6 सेमी), मध्यम (15–20 सेमी) और गहरी जुताई (25–30 सेमी); 35–45 सेमी से अधिक गहराई सब-सॉइलिंग कहलाती है।"),
    q("PDF",
      "Consider the following implements used in seedbed preparation:\n1. Mouldboard plough  2. Disc harrow  3. Chisel plough  4. Spike-tooth harrow\nWhich of the above are strictly classified as PRIMARY tillage implements?",
      "बीज शैय्या तैयारी में प्रयुक्त निम्नलिखित उपकरणों पर विचार करें:\n1. मोल्डबोर्ड हल  2. डिस्क हैरो  3. चिसेल हल  4. स्पाइक-टूथ हैरो\nइनमें से कौन से उपकरण सख्ती से प्राथमिक जुताई (Primary Tillage) की श्रेणी में आते हैं?",
      ["1 and 2 only", "1 and 3 only", "2 and 4 only", "1, 2 and 3 only"],
      ["केवल 1 और 2", "केवल 1 और 3", "केवल 2 और 4", "केवल 1, 2 और 3"],
      1,
      "Mouldboard plough and chisel plough are primary tillage implements; disc harrow and spike-tooth harrow are secondary tillage implements used for clod crushing and levelling.",
      "मोल्डबोर्ड हल और चिसेल हल प्राथमिक जुताई उपकरण हैं, जबकि डिस्क हैरो और स्पाइक-टूथ हैरो द्वितीयक जुताई उपकरण हैं।"),
    q("PDF",
      "In transplanted lowland rice cultivation, puddling is performed in standing water primarily to induce which soil physical change?",
      "रोपाई वाले निचले धान की खेती में खड़े पानी में पडलिंग (कद्दू करना) मुख्य रूप से किस मृदा भौतिक परिवर्तन को प्रेरित करने के लिए की जाती है?",
      ["Aggregate breakdown and reduced percolation", "Aggregate stabilization and faster drainage", "Bulk density reduction and higher aeration", "Macropore expansion and deep leaching"],
      ["मृदा समुच्चय टूटना और कम रिसाव", "मृदा समुच्चय स्थिरीकरण और तेज जल निकास", "स्थूल घनत्व घटना और उच्च वायु संचार", "स्थूल रंध्र विस्तार और गहरा निक्षालन"],
      0,
      "Puddling destroys soil aggregates under saturated conditions, lowering hydraulic conductivity and creating an impervious plough pan that cuts percolation losses.",
      "पडलिंग संतृप्त अवस्था में मृदा समुच्चय तोड़कर नीचे एक अभेद्य परत बनाती है, जिससे जल रिसाव (Percolation) कम होता है।"),
    q("PDF",
      "Under the FAO framework of Conservation Agriculture (CA), what is the minimum permanent organic soil cover required on the soil surface after planting?",
      "FAO के संरक्षण कृषि (Conservation Agriculture) ढांचे के अंतर्गत बुवाई के बाद मृदा सतह पर न्यूनतम स्थायी जैविक आवरण कितना होना आवश्यक है?",
      ["At least 15%", "At least 20%", "At least 30%", "At least 50%"],
      ["कम से कम 15%", "कम से कम 20%", "कम से कम 30%", "कम से कम 50%"],
      2,
      "FAO defines Conservation Agriculture by three linked principles: minimal soil disturbance, >=30% permanent organic surface cover, and diversified crop rotations.",
      "FAO के अनुसार संरक्षण कृषि के 3 स्तंभ हैं: न्यूनतम जुताई, कम से कम 30% स्थायी फसल अवशेष आवरण और फसल विविधीकरण।"),
    q("PDF",
      "Which tillage system completely eliminates primary tillage while restricting secondary tillage exclusively to the narrow seed-placement zone?",
      "किस जुताई प्रणाली में प्राथमिक जुताई पूरी तरह समाप्त कर दी जाती है और द्वितीयक जुताई केवल संकीर्ण बीज-स्थापना क्षेत्र तक सीमित रहती है?",
      ["Minimum tillage", "Zero tillage", "Stubble mulch tillage", "Strip tillage"],
      ["न्यूनतम जुताई", "शून्य जुताई", "स्टबल मल्च जुताई", "पट्टीदार जुताई"],
      1,
      "Zero tillage (No-till) avoids all primary tillage and opens only a narrow slit for seed placement; minimum tillage reduces passes but does not eliminate primary tillage completely.",
      "शून्य जुताई में प्राथमिक जुताई पूरी तरह बंद रहती है और केवल बीज डालने हेतु संकीर्ण खाँचा बनाया जाता है।"),
    q("PDF",
      "In the rice–wheat belt of the Indo-Gangetic Plains, zero-tillage sowing of wheat immediately after rice harvest is most effective in suppressing which obnoxious weed?",
      "सिंधु-गंगा के मैदानी क्षेत्रों की धान–गेहूँ प्रणाली में धान कटाई के तुरंत बाद शून्य जुताई से गेहूँ बोने पर किस प्रमुख खरपतवार का प्रकोप सर्वाधिक घटता है?",
      ["Chenopodium album", "Phalaris minor", "Cyperus rotundus", "Convolvulus arvensis"],
      ["बथुआ (Chenopodium album)", "गेहूँसा (Phalaris minor)", "मोथा (Cyperus rotundus)", "हिरनखुरी (Convolvulus arvensis)"],
      1,
      "Leaving the soil undisturbed in zero-till wheat prevents buried Phalaris minor seeds from being brought to the top germination zone and advances sowing by 10–15 days.",
      "शून्य जुताई में मिट्टी न पलटने से गेहूँसा (Phalaris minor) के बीज ऊपरी अंकुरण परत में नहीं आ पाते और बुवाई 10–15 दिन पहले हो जाती है।"),
    q("PDF",
      "A farmer prepares the field, applies a light pre-sowing irrigation 12 days before sowing, waits for the first flush of weeds to emerge, and destroys them with a shallow pass before seeding. This technique is known as:",
      "एक किसान खेत तैयार कर बुवाई से 12 दिन पहले हल्की सिंचाई करता है, खरपतवारों के पहले अंकुरण की प्रतीक्षा करता है और फिर बुवाई से पहले उथली जुताई से उन्हें नष्ट कर देता है। इस तकनीक को क्या कहते हैं?",
      ["Blind tillage", "Stale seedbed", "Summer fallowing", "Conservation tillage"],
      ["अंधी जुताई", "स्टेल सीडबेड", "ग्रीष्मकालीन परती", "संरक्षण जुताई"],
      1,
      "Stale seedbed flushes and kills early weeds prior to sowing; blind tillage is performed after sowing but before crop emergence.",
      "स्टेल सीडबेड में बुवाई से पहले खरपतवार उगाकर नष्ट किए जाते हैं, जबकि अंधी जुताई बुवाई के बाद लेकिन अंकुरण से पहले की जाती है।"),
    q("PDF",
      "Which of the following statements regarding 'Soil Tilth' is INCORRECT?",
      "'मृदा टिल्ट' (Soil Tilth) के संदर्भ में निम्नलिखित में से कौन सा कथन असत्य (INCORRECT) है?",
      ["It reflects the physical condition of soil after tillage", "It is a dynamic property altered by implements", "It has nearly 1:1 capillary to non-capillary pores", "It permanently alters the sand-silt-clay percentage"],
      ["यह जुताई के बाद मृदा की भौतिक अवस्था दर्शाता है", "यह उपकरणों द्वारा बदला जाने वाला गतिशील गुण है", "इसमें सूक्ष्म व स्थूल रंध्र लगभग 1:1 होते हैं", "यह बालू-सिल्ट-क्ले प्रतिशत को स्थायी रूप से बदलता है"],
      3,
      "Sand-silt-clay percentage is soil texture—an inherent, permanent property unaffected by tillage. All other statements accurately describe soil tilth.",
      "बालू-सिल्ट-क्ले का प्रतिशत मृदा बनावट (Texture) है जो जुताई से कभी नहीं बदलती; अन्य सभी कथन टिल्ट के लिए सत्य हैं।"),
    q("PDF",
      "Given below are two statements regarding summer ploughing in rainfed regions:\nStatement I: Deep summer ploughing exposes soil-borne pupae, fungal spores, and perennial weed rhizomes to intense solar radiation.\nStatement II: Summer ploughing across the slope reduces rainwater infiltration during pre-monsoon showers.\nChoose the correct option:",
      "वर्षा आधारित क्षेत्रों में ग्रीष्मकालीन जुताई के संदर्भ में दो कथन दिए गए हैं:\nकथन I: गहरी ग्रीष्मकालीन जुताई से मिट्टी में छिपे प्यूपा, कवक बीजाणु और बहुवर्षीय खरपतवारों के प्रकंद तेज धूप में नष्ट हो जाते हैं।\nकथन II: ढलान के आर-पार ग्रीष्मकालीन जुताई से प्री-मानसून वर्षा जल का अंतःस्रवण (Infiltration) घटता है।\nसही विकल्प चुनें:",
      ["Both Statement I and II are true", "Both Statement I and II are false", "Statement I is true, Statement II is false", "Statement I is false, Statement II is true"],
      ["कथन I और II दोनों सत्य हैं", "कथन I और II दोनों असत्य हैं", "कथन I सत्य है, कथन II असत्य है", "कथन I असत्य है, कथन II सत्य है"],
      2,
      "Summer ploughing across the slope INCREASES rainwater infiltration and minimizes runoff; Statement I is true while Statement II is false.",
      "ढलान के आर-पार ग्रीष्मकालीन जुताई वर्षा जल के अंतःस्रवण को बढ़ाती है, घटाती नहीं; अतः कथन I सत्य और कथन II असत्य है।"),

    # 10 New IBPS AFO / CUET PG Level Questions on N01 Topic
    q("New",
      "Which farm implement features two mouldboards attached back-to-back on a common share to throw soil simultaneously to both sides for making ridges and furrows?",
      "किस कृषि उपकरण में एक साझा फाल पर पीठ से पीठ सटाकर दो मोल्डबोर्ड लगे होते हैं, जो मेड़ और नाली (Ridges & Furrows) बनाने हेतु दोनों ओर मिट्टी फेंकते हैं?",
      ["Turn-wrest plough", "Ridger plough", "Chisel plough", "Rotary plough"],
      ["टर्न-रेस्ट हल", "रिजर हल", "चिसेल हल", "रोटरी हल"],
      1,
      "A ridger (double mouldboard) plough throws soil equally to both left and right sides to form ridges and furrows; turn-wrest plough is a one-way reversible plough.",
      "रिजर हल (डबल मोल्डबोर्ड) दोनों ओर मिट्टी फेंककर मेड़ और नालियाँ बनाता है; टर्न-रेस्ट हल एक-तरफा पलट हल है।"),
    q("New",
      "Who is globally credited as the 'Father of Zero Tillage' for pioneering long-term no-till crop production research in the United States?",
      "संयुक्त राज्य अमेरिका में दीर्घकालिक शून्य जुताई (No-Till) अनुसंधान की शुरुआत करने के लिए किसे विश्व स्तर पर 'शून्य जुताई का जनक' माना जाता है?",
      ["Glubler B. Triplett", "Jethro Tull", "Edward Faulkner", "Rattan Lal"],
      ["ग्लबलर बी. ट्रिपलेट", "जेथ्रो टुल", "एडवर्ड फॉल्कनर", "रतन लाल"],
      0,
      "Glubler B. Triplett (along with D.M. Van Doren) pioneered modern zero-tillage research; Edward Faulkner authored 'Plowman's Folly' (1943).",
      "ग्लबलर बी. ट्रिपलेट को आधुनिक शून्य जुताई का जनक माना जाता है, जबकि एडवर्ड फॉल्कनर ने 'प्लोमैन्स फॉली' लिखी थी।"),
    q("New",
      "To shatter a compacted sub-surface plough pan located at 35–45 cm depth without inverting the fertile topsoil, an agronomist should recommend:",
      "उपजाऊ ऊपरी मिट्टी को पलटे बिना 35–45 सेमी गहराई पर बनी सख्त जुताई परत (Plough Pan) को तोड़ने के लिए सस्य वैज्ञानिक किस उपकरण की अनुशंसा करेगा?",
      ["Heavy disc plough", "Sub-soiler plough", "Tractor-drawn rotavator", "Disc harrow"],
      ["भारी डिस्क हल", "सब-सॉइलर हल", "ट्रैक्टर चालित रोटावेटर", "डिस्क हैरो"],
      1,
      "A sub-soiler shatters deep compacted hardpans (35–60 cm) without bringing infertile subsoil to the surface; disc ploughs invert soil at shallower depths.",
      "सब-सॉइलर ऊपरी उपजाऊ मिट्टी को पलटे बिना 35–60 सेमी गहराई तक कठोर परत को तोड़ देता है।"),
    q("New",
      "Which combination of non-selective burn-down herbicides is most widely recommended prior to direct seeding in a Zero-Tillage field?",
      "शून्य जुताई (Zero Tillage) वाले खेत में सीधी बुवाई से पहले खड़े खरपतवारों को साफ करने (Burn-down) हेतु किन नॉन-सेलेक्टिव शाकनाशियों का सर्वाधिक उपयोग होता है?",
      ["Pendimethalin or Atrazine", "Paraquat or Glyphosate", "Isoproturon or Sulfosulfuron", "Metribuzin or Clodinafop"],
      ["पेंडीमेथालिन या एट्राज़ीन", "पैराक्वाट या ग्लाइफोसेट", "आइसोप्रोट्यूरॉन या सल्फोसल्फ्यूरॉन", "मेट्रीब्यूज़िन या क्लोडिनाफॉप"],
      1,
      "Paraquat (contact) and Glyphosate (systemic) are non-selective burn-down herbicides with negligible soil residual activity, ideal before zero-till drilling.",
      "पैराक्वाट (संपर्क) और ग्लाइफोसेट (प्रणालीगत) नॉन-सेलेक्टिव शाकनाशी हैं जिनका मिट्टी में अवशेष प्रभाव नगण्य होता है।"),
    q("New",
      "Blind hoeing / blind tillage is a specialized intercultural practice most commonly adopted in which pair of crops?",
      "अंधी जुताई (Blind Hoeing / Blind Tillage) एक विशिष्ट अंतःसस्य क्रिया है, जो मुख्यतः किस फसल युग्म में अपनाई जाती है?",
      ["Rice and Wheat", "Sugarcane and Potato", "Mustard and Chickpea", "Soybean and Groundnut"],
      ["धान और गेहूँ", "गन्ना और आलू", "सरसों और चना", "सोयाबीन और मूँगफली"],
      1,
      "Slow-emerging crops like sugarcane and potato benefit from blind hoeing after planting but before emergence to break surface crust and uproot early weeds.",
      "गन्ना और आलू जैसी देर से अंकुरित होने वाली फसलों में बुवाई के बाद व अंकुरण से पहले पपड़ी तोड़ने हेतु अंधी जुताई की जाती है।"),
    q("New",
      "In the Indo-Gangetic rice–wheat system, what is the exact operational advantage of the 'Happy Seeder' over a conventional zero-till seed drill?",
      "सिंधु-गंगा की धान–गेहूँ प्रणाली में पारंपरिक ज़ीरो-टिल सीड ड्रिल की तुलना में 'हैप्पी सीडर' का सटीक परिचालन लाभ क्या है?",
      ["Performs deep sub-soiling during wheat sowing", "Drills wheat directly into heavy loose paddy straw", "Incorporates standing straw by full inversion", "Applies liquid urea and herbicide simultaneously"],
      ["गेहूँ बुवाई के दौरान गहरी सब-सॉइलिंग करना", "भारी ढीली धान की पराली में सीधे गेहूँ बोना", "खड़ी पराली को पूरी तरह मिट्टी में पलटना", "तरल यूरिया और शाकनाशी एक साथ डालना"],
      1,
      "Conventional zero-till drills choke in heavy loose combine-harvested paddy straw; Happy Seeder uses flail blades to clear the furrow strip and lay straw as surface mulch.",
      "पारंपरिक ज़ीरो-टिल ड्रिल भारी पराली में फँस जाती है, जबकि हैप्पी सीडर पराली हटाकर सीधे गेहूँ बोता है और उसे मल्च की तरह बिछा देता है।"),
    q("New",
      "Which tillage operation is specifically designed to retain standing crop stubbles on the soil surface using V-shaped sweep blades to check wind erosion in arid plains?",
      "शुष्क मैदानों में वायु अपरदन रोकने हेतु V-आकार के स्वीप ब्लेड से फसल के ठूंठों को सतह पर बनाए रखने वाली जुताई कौन सी है?",
      ["Clean tillage", "Stubble mulch tillage", "Rotational tillage", "Wet puddling tillage"],
      ["क्लीन टिलेज", "स्टबल मल्च टिलेज", "रोटेशनल टिलेज", "वेट पडलिंग टिलेज"],
      1,
      "Stubble mulch tillage undercuts weed roots with sweep/blade implements while keeping crop residues upright on the surface to reduce wind velocity and evaporation.",
      "स्टबल मल्च टिलेज में स्वीप ब्लेड से खरपतवार काटकर फसल अवशेष सतह पर छोड़े जाते हैं जिससे वायु अपरदन व वाष्पीकरण घटता है।"),
    q("New",
      "Match List I (Tillage Term) with List II (Key Feature):\nA. Primary tillage — 1. Clod crushing & levelling\nB. Secondary tillage — 2. Opening compact soil\nC. Off-season tillage — 3. Conditioning soil during fallow\nD. Sub-soiling — 4. Breaking hardpan >35 cm\nChoose the correct match:",
      "सूची I (जुताई शब्द) को सूची II (प्रमुख विशेषता) से सुमेलित करें:\nA. प्राथमिक जुताई — 1. ढेले तोड़ना व समतलीकरण\nB. द्वितीयक जुताई — 2. सख्त मिट्टी को खोलना\nC. ऑफ-सीजन जुताई — 3. परती अवधि में मिट्टी तैयार करना\nD. सब-सॉइलिंग — 4. >35 सेमी कठोर परत तोड़ना\nसही मिलान चुनें:",
      ["A-2, B-1, C-3, D-4", "A-1, B-2, C-3, D-4", "A-2, B-3, C-1, D-4", "A-3, B-1, C-4, D-2"],
      ["A-2, B-1, C-3, D-4", "A-1, B-2, C-3, D-4", "A-2, B-3, C-1, D-4", "A-3, B-1, C-4, D-2"],
      0,
      "Primary tillage opens compact soil (2), secondary tillage crushes clods and levels (1), off-season tillage conditions fallow soil (3), and sub-soiling shatters deep hardpans (4).",
      "प्राथमिक जुताई मिट्टी खोलती है (2), द्वितीयक जुताई ढेले तोड़कर समतल करती है (1), ऑफ-सीजन जुताई परती में होती है (3) और सब-सॉइलिंग कठोर परत तोड़ती है (4)।"),
    q("New",
      "In Precision Agriculture, the technology that adjusts seed, fertilizer, or pesticide application rates automatically across sub-field zones using GPS prescription maps is:",
      "परिशुद्ध कृषि (Precision Agriculture) में GPS मैप के आधार पर खेत के विभिन्न हिस्सों में बीज, उर्वरक या कीटनाशी की मात्रा स्वचालित रूप से बदलने वाली तकनीक कौन सी है?",
      ["Remote Sensing Index (RSI)", "Variable Rate Technology (VRT)", "Global Navigation Telemetry (GNT)", "Automated Drip Fertigation (ADF)"],
      ["रिमोट सेंसिंग इंडेक्स (RSI)", "वेरिएबल रेट टेक्नोलॉजी (VRT)", "ग्लोबल नेविगेशन टेलीमेट्री (GNT)", "ऑटोमेटेड ड्रिप फर्टिगेशन (ADF)"],
      1,
      "Variable Rate Technology (VRT) links GPS/GIS prescription maps with smart applicators to vary input doses according to spatial soil/crop variability.",
      "वेरिएबल रेट टेक्नोलॉजी (VRT) GPS/GIS मैप के अनुसार खेत की स्थानिक विविधता के अनुरूप सटीक मात्रा में इनपुट देती है।"),
    q("New",
      "At which soil moisture consistency stage is tillage of heavy clay (Vertisol) soils considered optimal with minimum draft and maximum friability?",
      "भारी चिकनी (वर्टिसोल) मृदाओं में न्यूनतम खिंचाव (Draft) और अधिकतम भुरभुरेपन के लिए किस मृदा नमी अवस्था पर जुताई सर्वोत्तम मानी जाती है?",
      ["Plastic limit", "Friable consistency", "Liquid limit", "Sticky point"],
      ["सुघट्य सीमा (Plastic Limit)", "भुरभुरी अवस्था (Friable Consistency)", "द्रव सीमा (Liquid Limit)", "चिपचिपा बिंदु (Sticky Point)"],
      1,
      "Tilling clay soils in the friable consistency range (below the lower plastic limit) yields crumbly aggregates without clod formation or smearing.",
      "चिकनी मिट्टी की जुताई भुरभुरी अवस्था (प्लास्टिक सीमा से नीचे) में करने पर बड़े ढेले नहीं बनते और सर्वोत्तम टिल्ट प्राप्त होती है।"),
]

TEST2_N02 = [
    # 10 PDF-Grounded Exam-Grade Questions (N02: Cropping Systems, Patterns & Crop Rotation)
    q("PDF",
      "A farm has a Net Sown Area (NSA) of 4.0 hectares. During one agricultural year, the farmer cultivates 4.0 ha in Kharif, 3.0 ha in Rabi, and 1.0 ha in Zaid. What is the Cropping Intensity (CI)?",
      "एक फार्म का शुद्ध बोया गया क्षेत्र (NSA) 4.0 हेक्टेयर है। एक कृषि वर्ष में किसान खरीफ में 4.0 हेक्टेयर, रबी में 3.0 हेक्टेयर और जायद में 1.0 हेक्टेयर खेती करता है। फसल सघनता (CI) क्या होगी?",
      ["150%", "175%", "200%", "225%"],
      ["150%", "175%", "200%", "225%"],
      2,
      "Gross Cropped Area (GCA) = 4.0 + 3.0 + 1.0 = 8.0 ha. CI = (GCA / NSA) × 100 = (8.0 / 4.0) × 100 = 200%.",
      "सकल बोया गया क्षेत्र (GCA) = 4 + 3 + 1 = 8 हेक्टेयर। फसल सघनता = (8 / 4) × 100 = 200%।"),
    q("PDF",
      "In a Maize + Soybean intercropping trial, sole maize yields 40 q/ha and sole soybean yields 20 q/ha. In intercropping, maize yields 30 q/ha and soybean yields 10 q/ha. What is the Land Equivalent Ratio (LER)?",
      "मक्का + सोयाबीन अंतरफसल परीक्षण में एकल मक्का 40 क्विं/हे और एकल सोयाबीन 20 क्विं/हे उपज देती है। अंतरफसल में मक्का 30 क्विं/हे और सोयाबीन 10 क्विं/हे मिलती है। LER कितना होगा?",
      ["1.00", "1.15", "1.25", "1.50"],
      ["1.00", "1.15", "1.25", "1.50"],
      2,
      "LER = (30/40) + (10/20) = 0.75 + 0.50 = 1.25, indicating a 25% land-use efficiency advantage over sole cropping.",
      "LER = (30/40) + (10/20) = 0.75 + 0.50 = 1.25, जो एकल फसल पर 25% भूमि बचत दर्शाता है।"),
    q("PDF",
      "Which cropping index was specifically proposed by Hiebsch (1978) to overcome the inability of LER to account for differences in crop maturity durations?",
      "फसलों की पकने की अवधि में अंतर को शामिल न कर पाने की LER की सीमा को दूर करने के लिए हिब्सच (1978) ने कौन सा सूचकांक प्रस्तावित किया था?",
      ["Relative Crowding Coefficient (RCC)", "Area Time Equivalency Ratio (ATER)", "Multiple Cropping Index (MCI)", "Competitive Ratio (CR)"],
      ["रिलेटिव क्राउडिंग गुणांक (RCC)", "एरिया टाइम इक्विवैलेंसी रेशियो (ATER)", "मल्टीपल क्रॉपिंग इंडेक्स (MCI)", "कम्पेटिटिव रेशियो (CR)"],
      1,
      "ATER incorporates both land area and crop duration (t_i / T), giving a more realistic evaluation when component crops have unequal durations.",
      "ATER भूमि क्षेत्र और फसल अवधि दोनों को शामिल करता है, जिससे अलग-अलग अवधि वाली फसलों का सही मूल्यांकन होता है।"),
    q("PDF",
      "Match the Indian agro-regional classification frameworks with their respective number of delineated units:\nA. Planning Commission Agro-Climatic Zones — 1. 127\nB. NBSS&LUP Agro-Ecological Regions — 2. 15\nC. NARP (ICAR) Agro-Climatic Zones — 3. 20\nD. NBSS&LUP Agro-Ecological Sub-Regions — 4. 60",
      "भारतीय कृषि-क्षेत्रीय वर्गीकरण प्रणालियों को उनकी इकाइयों की संख्या से सुमेलित करें:\nA. योजना आयोग कृषि-जलवायु क्षेत्र — 1. 127\nB. NBSS&LUP कृषि-पारिस्थितिक क्षेत्र — 2. 15\nC. NARP (ICAR) कृषि-जलवायु क्षेत्र — 3. 20\nD. NBSS&LUP कृषि-पारिस्थितिक उप-क्षेत्र — 4. 60",
      ["A-2, B-3, C-1, D-4", "A-3, B-2, C-1, D-4", "A-2, B-1, C-3, D-4", "A-4, B-3, C-2, D-1"],
      ["A-2, B-3, C-1, D-4", "A-3, B-2, C-1, D-4", "A-2, B-1, C-3, D-4", "A-4, B-3, C-2, D-1"],
      0,
      "Planning Commission = 15 ACZs; NBSS&LUP = 20 AERs and 60 AESRs; NARP (ICAR) = 127 Agro-Climatic Zones.",
      "योजना आयोग = 15, NBSS&LUP = 20 AER व 60 AESR, तथा NARP (ICAR) = 127 कृषि-जलवायु क्षेत्र।"),
    q("PDF",
      "In the standard Indian rainfall classification, 'Dryland Farming' is distinguished from 'Dry Farming' and 'Rainfed Farming' by an annual rainfall range of:",
      "मानक भारतीय वर्षा वर्गीकरण में 'शुष्क भूमि खेती' (Dryland Farming) को 'शुष्क खेती' और 'वर्षा आधारित खेती' से किस वार्षिक वर्षा सीमा द्वारा अलग किया जाता है?",
      ["Less than 500 mm", "500–750 mm", "750–1150 mm", "1150–1500 mm"],
      ["500 मिमी से कम", "500–750 मिमी", "750–1150 मिमी", "1150–1500 मिमी"],
      2,
      "Dry farming: <750 mm (LGP <75 days); Dryland farming: 750–1150 mm (LGP 75–120 days); Rainfed farming: >1150 mm (LGP >120 days).",
      "शुष्क खेती: <750 मिमी; शुष्क भूमि खेती: 750–1150 मिमी; वर्षा आधारित खेती: >1150 मिमी।"),
    q("PDF",
      "Cultivating Blackgram (Urdbean) between rows of Maize represents which type of intercropping interaction, owing to completely non-overlapping peak nutrient demand periods?",
      "मक्का की पंक्तियों के बीच उड़द की खेती, पोषक तत्व माँग के चरम समय के अलग-अलग होने के कारण, किस प्रकार की अंतरफसल प्रणाली का उदाहरण है?",
      ["Companion cropping", "Parallel cropping", "Synergistic cropping", "Multi-storeyed cropping"],
      ["सहचर फसल (Companion)", "समानांतर फसल (Parallel)", "सहक्रियात्मक फसल (Synergistic)", "बहु-मंजिला फसल (Multi-storeyed)"],
      1,
      "In parallel cropping (e.g., Maize + Urdbean/Moongbean), two crops of dissimilar growth habits have zero mutual competition because their peak demand periods do not coincide.",
      "समानांतर फसल (मक्का + उड़द/मूँग) में दोनों फसलों की चरम पोषक माँग का समय अलग होने से प्रतिस्पर्धा शून्य रहती है।"),
    q("PDF",
      "What is the fundamental agronomic distinction between 'Mixed Cropping' and 'Intercropping'?",
      "'मिश्रित फसल' (Mixed Cropping) और 'अंतरफसल' (Intercropping) के बीच मौलिक सस्य वैज्ञानिक अंतर क्या है?",
      ["Number of crops grown per year", "Presence of a definite row geometry", "Use of irrigation versus rainfed moisture", "Inclusion of legumes versus cereals"],
      ["प्रति वर्ष उगाई गई फसलों की संख्या", "निश्चित पंक्ति व्यवस्था की उपस्थिति", "सिंचित बनाम वर्षा आधारित नमी का उपयोग", "दलहन बनाम अनाज का समावेश"],
      1,
      "Intercropping follows a definite geometric row ratio (e.g., 2:1 or 4:2), whereas mixed cropping involves broadcasting mixed seeds without any distinct row arrangement.",
      "अंतरफसल में निश्चित पंक्ति अनुपात होता है, जबकि मिश्रित फसल में बिना किसी पंक्ति व्यवस्था के बीज मिलाकर छिड़के जाते हैं।"),
    q("PDF",
      "Broadcasting lathyrus or lentil seeds into a standing paddy crop 10–15 days prior to rice harvest to utilize residual soil moisture is a classic example of:",
      "शेष मृदा नमी का उपयोग करने के लिए धान की कटाई से 10–15 दिन पहले खड़ी फसल में खेसारी या मसूर के बीज छिड़कना किसका उत्कृष्ट उदाहरण है?",
      ["Sequential cropping", "Ratoon cropping", "Relay cropping", "Alley cropping"],
      ["अनुक्रमिक फसल", "पेड़ी फसल (Ratoon)", "रिले क्रॉपिंग (Relay)", "एले क्रॉपिंग (Alley)"],
      2,
      "Relay cropping (locally called Utera in MP/Chhattisgarh and Paira in Bihar/WB) overlaps the end of the first crop with the start of the succeeding crop.",
      "रिले क्रॉपिंग (उतेरा/पैरा) में पहली फसल कटने से पहले दूसरी फसल बोकर अवशिष्ट नमी का लाभ उठाया जाता है।"),
    q("PDF",
      "Which of the following violates the core agronomic principles of a sustainable crop rotation?",
      "निम्नलिखित में से कौन सा अभ्यास टिकाऊ फसल चक्र (Crop Rotation) के मूल सस्य वैज्ञानिक सिद्धांतों का उल्लंघन करता है?",
      ["Alternating tap-rooted with fibrous-rooted crops", "Following exhaustive cereals with N-fixing legumes", "Repeating crops of the same botanical family", "Rotating high-water crops with low-water crops"],
      ["गहरी जड़ के बाद उथली जड़ वाली फसल लेना", "अनाज के बाद नाइट्रोजन स्थिरीकरण दलहन लेना", "एक ही वानस्पतिक कुल की फसलें बार-बार दोहराना", "अधिक जल वाली फसल के बाद कम जल वाली फसल लेना"],
      2,
      "Repeating crops from the same botanical family builds up host-specific pathogens, nematodes, and weeds, violating crop rotation principles.",
      "एक ही वानस्पतिक कुल की फसलें बार-बार उगाने से विशिष्ट रोग, सूत्रकृमि और खरपतवार बढ़ जाते हैं।"),
    q("PDF",
      "Calculate the Cropping Intensity of a 2-year crop rotation: Maize – Potato – Onion – Sugarcane (1 year) on the same plot.",
      "एक ही खेत में 2-वर्षीय फसल चक्र: मक्का – आलू – प्याज – गन्ना (1 वर्ष) की फसल सघनता (Cropping Intensity) कितनी होगी?",
      ["150%", "200%", "250%", "300%"],
      ["150%", "200%", "250%", "300%"],
      1,
      "Total crops = 4 (Maize, Potato, Onion, Sugarcane) grown over 2 years. Rotation Intensity = (4 / 2) × 100 = 200%.",
      "2 वर्षों में कुल 4 फसलें उगाई गईं। फसल चक्र सघनता = (4 / 2) × 100 = 200%।"),

    # 10 New IBPS AFO / CUET PG Level Questions on N02 Topic
    q("New",
      "In a Sugarcane + Potato intercropping system where the individual yield of both crops exceeds their respective pure-stand yields per unit area, the interaction is classified as:",
      "गन्ना + आलू अंतरफसल प्रणाली में जब दोनों फसलों की उपज प्रति इकाई क्षेत्र उनकी शुद्ध फसल की तुलना में अधिक हो जाती है, तो इस अंतःक्रिया को क्या कहा जाता है?",
      ["Parallel cropping", "Synergistic cropping", "Companion cropping", "Augmenting cropping"],
      ["समानांतर फसल", "सहक्रियात्मक फसल (Synergistic)", "सहचर फसल (Companion)", "संवर्धक फसल (Augmenting)"],
      1,
      "Synergistic cropping occurs when both component crops yield higher together than in sole stands (e.g., Sugarcane + Potato); in companion cropping, yields equal sole stands.",
      "सहक्रियात्मक फसल (गन्ना + आलू) में दोनों फसलों की उपज शुद्ध फसल से अधिक होती है, जबकि सहचर फसल में बराबर रहती है।"),
    q("New",
      "Cultivating arable food crops in the spaces between hedgerows of pruned leguminous trees such as Leucaena leucocephala or Gliricidia sepium is termed:",
      "सुबबूल (Leucaena leucocephala) या ग्लिरिसिडिया जैसे दलहनी वृक्षों की कतारों के बीच के गलियारों में खाद्यान्न फसलें उगाना क्या कहलाता है?",
      ["Ley farming", "Alley cropping", "Strip cropping", "Taungya system"],
      ["ले फार्मिंग", "एले क्रॉपिंग", "पट्टीदार खेती", "टॉन्ग्या प्रणाली"],
      1,
      "Alley cropping (hedgerow intercropping) pairs pruned N-fixing tree rows with arable alleys; Ley farming rotates grain crops with grass/legume pastures.",
      "एले क्रॉपिंग में दलहनी पेड़ों की कतारों के बीच फसल उगाई जाती है, जबकि ले फार्मिंग में अनाज के साथ चारा घास का चक्रण होता है।"),
    q("New",
      "In the Replacement Series of intercropping, if the calculated Aggressivity value (A_ab) equals ZERO, what does it signify about the two component crops?",
      "अंतरफसल की प्रतिस्थापन श्रृंखला (Replacement Series) में यदि आक्रामकता मान (Aggressivity, A_ab) शून्य (0) हो, तो यह दोनों घटक फसलों के बारे में क्या दर्शाता है?",
      ["Crop A strongly dominates Crop B", "Crop B strongly dominates Crop A", "Both crops are equally competitive", "Both crops show mutual synergism"],
      ["फसल A, फसल B पर हावी है", "फसल B, फसल A पर हावी है", "दोनों फसलें समान रूप से प्रतिस्पर्धी हैं", "दोनों फसलों में परस्पर सहक्रिया है"],
      2,
      "Aggressivity (McGilchrist, 1965) = 0 indicates equal competitive ability; A_ab > 0 means A dominates B, and A_ab < 0 means B dominates A.",
      "A_ab = 0 का अर्थ है दोनों फसलें बराबर प्रतिस्पर्धी हैं; धनात्मक मान A का और ऋणात्मक मान B का प्रभुत्व दिखाता है।"),
    q("New",
      "Which vertical cropping system combines Coconut + Black Pepper + Cocoa + Pineapple to maximize interception of solar radiation and root-zone stratification?",
      "सौर विकिरण के अधिकतम उपयोग और जड़-क्षेत्र स्तरीकरण के लिए नारियल + काली मिर्च + कोको + अनानास को एक साथ उगाने वाली प्रणाली कौन सी है?",
      ["Sequential cropping", "Multi-storeyed cropping", "Alley cropping", "Strip intercropping"],
      ["अनुक्रमिक फसल", "बहु-मंजिला फसल", "एले क्रॉपिंग", "पट्टीदार अंतरफसल"],
      1,
      "Multi-storeyed (multi-tier) cropping utilizes different canopy heights and rooting depths simultaneously, widely practiced in Kerala plantation belts.",
      "बहु-मंजिला फसल प्रणाली में अलग-अलग ऊँचाई और जड़ गहराई की फसलें प्रकाश व मृदा संसाधनों का सर्वाधिक दोहन करती हैं।"),
    q("New",
      "The age-old shifting cultivation practice known as 'Jhum' in North-East India is regionally referred to as 'Dahiya' and 'Bewar' in which Indian state?",
      "उत्तर-पूर्व भारत में 'झूम' के नाम से प्रसिद्ध स्थानांतरण कृषि को भारत के किस राज्य में क्षेत्रीय रूप से 'दहिया' और 'बेवर' कहा जाता है?",
      ["Odisha", "Madhya Pradesh", "Jharkhand", "Rajasthan"],
      ["ओडिशा", "मध्य प्रदेश", "झारखंड", "राजस्थान"],
      1,
      "Shifting cultivation is called Bewar/Dahiya in Madhya Pradesh, Podu/Penda in Andhra Pradesh/Odisha, and Kumari in Western Ghats.",
      "स्थानांतरण कृषि को मध्य प्रदेश में बेवर/दहिया, आंध्र प्रदेश/ओडिशा में पोडू और पश्चिमी घाट में कुमारी कहा जाता है।"),
    q("New",
      "Rotating arable grain crops with temporary grass or legume pastures for 2–4 years specifically to restore soil organic matter and structure is known as:",
      "मृदा जैविक पदार्थ और संरचना को पुनर्स्थापित करने के लिए अनाज फसलों के साथ 2–4 वर्षों तक अस्थायी घास/दलहनी चरागाह का चक्रण क्या कहलाता है?",
      ["Ranching system", "Ley farming", "Organic farming", "Catch cropping"],
      ["रैंचिंग प्रणाली", "ले फार्मिंग", "जैविक खेती", "कैच क्रॉपिंग"],
      1,
      "Ley farming alternates arable crops with temporary grass/legume leys; catch crops are short-duration crops grown to utilize residual moisture or escape a failed season.",
      "ले फार्मिंग में अनाज फसलों के साथ अस्थायी चारा घास/दलहन का चक्रण किया जाता है ताकि मृदा स्वास्थ्य सुधरे।"),
    q("New",
      "Planting a border of Marigold around Tomato (against Helicoverpa) or Okra around Cotton (against spotted bollworm) is an IPM-aligned example of:",
      "टमाटर के चारों ओर गेंदा (हेलिकोवर्पा हेतु) या कपास के चारों ओर भिंडी (चित्तीदार सुंडी हेतु) लगाना IPM से जुड़ी किस फसल प्रणाली का उदाहरण है?",
      ["Guard cropping", "Trap cropping", "Nurse cropping", "Catch cropping"],
      ["रक्षक फसल (Guard)", "जाल फसल (Trap)", "नर्स फसल (Nurse)", "कैच फसल (Catch)"],
      1,
      "Trap crops attract insect pests away from the main cash crop; guard crops (e.g., safflower around chickpea) protect mechanically against stray cattle/wind.",
      "जाल फसलें (Trap Crops) कीटों को मुख्य फसल से दूर आकर्षित करती हैं, जबकि रक्षक फसलें पशुओं या हवा से सुरक्षा देती हैं।"),
    q("New",
      "Which cropping system occupies the single largest cultivated area (~10.5 million hectares) across India?",
      "भारत में सर्वाधिक कृषि क्षेत्रफल (~10.5 मिलियन हेक्टेयर) में फैली सबसे प्रमुख फसल प्रणाली कौन सी है?",
      ["Rice–Rice", "Rice–Wheat", "Soybean–Wheat", "Cotton–Wheat"],
      ["धान–धान", "धान–गेहूँ", "सोयाबीन–गेहूँ", "कपास–गेहूँ"],
      1,
      "Rice–Wheat is India's dominant cropping system (~10.5 Mha), concentrated in Punjab, Haryana, Uttar Pradesh, Bihar, and West Bengal.",
      "धान–गेहूँ भारत की सबसे बड़ी फसल प्रणाली (~10.5 मिलियन हेक्टेयर) है जो मुख्यतः सिंधु-गंगा के मैदानों में प्रचलित है।"),
    q("New",
      "In Dry Farming zones receiving less than 750 mm annual rainfall, the typical Length of Growing Period (LGP) is:",
      "750 मिमी से कम वार्षिक वर्षा वाले शुष्क खेती (Dry Farming) क्षेत्रों में सामान्य फसल वृद्धि अवधि (LGP) कितनी होती है?",
      ["Less than 75 days", "75 to 120 days", "120 to 150 days", "More than 150 days"],
      ["75 दिन से कम", "75 से 120 दिन", "120 से 150 दिन", "150 दिन से अधिक"],
      0,
      "Dry farming (<750 mm) has LGP <75 days; Dryland farming (750–1150 mm) has LGP 75–120 days; Rainfed farming (>1150 mm) has LGP >120 days.",
      "शुष्क खेती में LGP 75 दिन से कम, शुष्क भूमि खेती में 75–120 दिन और वर्षा आधारित खेती में 120 दिन से अधिक होती है।"),
    q("New",
      "Sowing a fast-growing short-duration crop like Toria or Moongbean immediately after the failure of the main Kharif crop to salvage farm income is called:",
      "मुख्य खरीफ फसल के विफल होने पर तुरंत तोरिया या मूँग जैसी कम अवधि की फसल बोकर आय बचाने को क्या कहते हैं?",
      ["Relay cropping", "Catch cropping", "Ratoon cropping", "Alley cropping"],
      ["रिले क्रॉपिंग", "कैच क्रॉपिंग", "पेड़ी फसल", "एले क्रॉपिंग"],
      1,
      "Catch (emergency/contingent) crops are quick-maturing crops sown to catch the remaining season after a main crop fails or between two main seasons.",
      "कैच क्रॉप (आकस्मिक फसल) मुख्य फसल खराब होने पर या दो मौसमों के बीच बचे समय का लाभ उठाने के लिए बोई जाती है।"),
]

# Combined Revision Test 1C (25 Qs mixing N01 + N02 with balanced A/B/C/D answer distribution)
TEST3_COMBINED = [
    TEST1_N01[0], TEST1_N01[1], TEST1_N01[2], TEST1_N01[3], TEST1_N01[4],
    TEST1_N01[6], TEST1_N01[7], TEST1_N01[8], TEST1_N01[9], TEST1_N01[10],
    TEST1_N01[11], TEST1_N01[17],
    TEST2_N02[0], TEST2_N02[1], TEST2_N02[2], TEST2_N02[3], TEST2_N02[4],
    TEST2_N02[5], TEST2_N02[6], TEST2_N02[7], TEST2_N02[8], TEST2_N02[10],
    TEST2_N02[12], TEST2_N02[16], TEST2_N02[18],
]
TEST3_COMBINED = [dict(item, source_type="Combined_N01_N02") for item in TEST3_COMBINED]


def balance_answer_positions(qs):
    """Deterministically rotate/swap options so A, B, C, D are evenly distributed (~25% each)."""
    balanced = []
    for i, item in enumerate(qs):
        qcopy = dict(item)
        oe = list(qcopy["oe"])
        oh = list(qcopy["oh"])
        old_a = qcopy["a"]
        target_a = i % 4
        if old_a != target_a:
            oe[old_a], oe[target_a] = oe[target_a], oe[old_a]
            oh[old_a], oh[target_a] = oh[target_a], oh[old_a]
            qcopy["oe"] = oe
            qcopy["oh"] = oh
            qcopy["a"] = target_a
        balanced.append(qcopy)
    return balanced

TEST1_N01 = balance_answer_positions(TEST1_N01)
TEST2_N02 = balance_answer_positions(TEST2_N02)
TEST3_COMBINED = balance_answer_positions(TEST3_COMBINED)

packages = [
    ("day01_test1", "Day 1 · Test 1A: N01 Principles of Agronomy, Tillage & Seedbed Preparation", TEST1_N01, 20 * 60),
    ("day01_test2", "Day 1 · Test 1B: N02 Cropping Systems, Patterns & Crop Rotation", TEST2_N02, 20 * 60),
    ("day01_test3", "Day 1 · Test 1C: Combined Revision (N01 + N02)", TEST3_COMBINED, 25 * 60),
]

all_ok = True
for slug, title, qs, dur in packages:
    ok, issues = audit_mcq_set(qs, slug)
    dist = {k: sum(1 for x in qs if x["a"] == k) for k in range(4)}
    print(f"AUDIT {slug} ({len(qs)} Qs) | Dist={dist} | PASS={ok}")
    for iss in issues:
        print("  ISSUE:", iss)
        all_ok = False

if not all_ok:
    raise SystemExit("MCQ Quality Gate FAILED — fix issues before generating HTML!")

master_bank = []
qid_counter = 1
for slug, title, qs, dur in packages:
    tjson = os.path.join(TESTS_DIR, f"{slug}.json")
    thtml = os.path.join(HTML_DIR, f"{slug}.html")
    with open(tjson, "w", encoding="utf-8") as f:
        json.dump({"slug": slug, "title": title, "day": 1, "duration_seconds": dur, "questions": qs}, f, indent=2, ensure_ascii=False)
    generate_bilingual_cbt_html(title=title, questions=qs, duration_seconds=dur, output_path=thtml)
    print(f"BUILT {slug}: {len(qs)} Qs -> {thtml} ({os.path.getsize(thtml):,} bytes)")

    for item in qs:
        master_bank.append({
            "q_id": f"AQW-D01-{qid_counter:04d}",
            "day": 1,
            "phase": "Phase 1: Core Syllabus",
            "test_slot": slug,
            "note_id": "N01" if slug == "day01_test1" else ("N02" if slug == "day01_test2" else "N01+N02"),
            "subject": "Agronomy",
            "source_type": item["source_type"],
            "qe": item["qe"],
            "qh": item["qh"],
            "oe": item["oe"],
            "oh": item["oh"],
            "a": item["a"],
            "ee": item["ee"],
            "eh": item["eh"],
        })
        qid_counter += 1

bank_path = os.path.join(REPO, "content", "master_question_bank.json")
with open(bank_path, "w", encoding="utf-8") as f:
    json.dump({"total_questions": len(master_bank), "questions": master_bank}, f, indent=2, ensure_ascii=False)

preview_path = os.path.join(OUT_PREVIEW_DIR, "Day01_Test1_N01_Agronomy_Tillage_CBT.html")
shutil.copy2(os.path.join(HTML_DIR, "day01_test1.html"), preview_path)
print("UPGRADED PREVIEW READY:", preview_path)
