#!/usr/bin/env python3
"""
Builds Day 2 (21 Dec 2026) Coaching Package for CUET PG Agriculture 2027 (SCQP01):
- Test 2A (10:00 AM): N03 Weed Classification & Integrated Weed Management (20 Qs: 10 PDF + 10 New)
- Test 2B (03:00 PM): N04 Irrigation Methods, Water Management & Dryland Agriculture (20 Qs: 10 PDF + 10 New)
- Test 2C (05:00 PM): Combined Revision (N03 + N04, 25 Qs)
Calibrated strictly to IBPS AFO 2024-2025 & NTA CUET PG SCQP01 rigor and audited by mcq_quality_gate.py.
"""

import json
import os
import sys

REPO = "/working_dir/c_33526198ad4667e6/CUET-PG-2027"
sys.path.insert(0, os.path.join(REPO, "coaching_engine"))
from html_cbt_generator import generate_bilingual_cbt_html
from mcq_quality_gate import audit_mcq_set

TESTS_DIR = os.path.join(REPO, "content", "tests")
HTML_DIR = os.path.join(REPO, "content", "html")
os.makedirs(TESTS_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)


def q(src, qe, qh, oe, oh, a, ee, eh):
    return {"s": "A", "source_type": src, "qe": qe, "qh": qh, "oe": oe, "oh": oh, "a": a, "ee": ee, "eh": eh}


def balance_answer_positions(qs):
    balanced = []
    for i, item in enumerate(qs):
        qcopy = dict(item)
        oe, oh = list(qcopy["oe"]), list(qcopy["oh"])
        old_a, target_a = qcopy["a"], i % 4
        if old_a != target_a:
            oe[old_a], oe[target_a] = oe[target_a], oe[old_a]
            oh[old_a], oh[target_a] = oh[target_a], oh[old_a]
            qcopy["oe"], qcopy["oh"], qcopy["a"] = oe, oh, target_a
        balanced.append(qcopy)
    return balanced


TEST2A_N03 = [
    q("PDF",
      "Which parasitic weed is strictly classified as a TOTAL ROOT PARASITE (holoparasite) predominantly infesting Solanaceous crops and tobacco?",
      "कौन सा परजीवी खरपतवार सख्ती से 'पूर्ण जड़ परजीवी' (Total Root Parasite) की श्रेणी में आता है जो मुख्यतः सोलेनेसी फसलों और तंबाकू को प्रभावित करता है?",
      ["Cuscuta reflexa", "Orobanche cernua", "Striga asiatica", "Loranthus longiflorus"],
      ["अमरबेल (Cuscuta reflexa)", "ओरोबैंकी (Orobanche cernua)", "स्ट्राइगा (Striga asiatica)", "लोरैंथस (Loranthus longiflorus)"],
      1,
      "CL-OS mnemonic: Cuscuta = Total Stem, Loranthus = Partial Stem, Orobanche = Total Root (tobacco/mustard/solanaceous), Striga = Partial Root (sorghum/maize/sugarcane).",
      "CL-OS नियम: अमरबेल (पूर्ण तना), लोरैंथस (आंशिक तना), ओरोबैंकी (पूर्ण जड़ - तंबाकू/सरसों), स्ट्राइगा (आंशिक जड़ - ज्वार/गन्ना)।"),
    q("PDF",
      "The classic bio-control agent Zygogramma bicolorata (Mexican beetle), introduced in India in 1983, is host-specific against which invasive weed?",
      "भारत में 1983 में लाया गया जैविक नियंत्रण कीट 'ज़ाइगोग्रामा बाइकोलोराटा' (मेक्सिकन बीटल) किस आक्रामक खरपतवार के विरुद्ध विशिष्ट रूप से प्रभावी है?",
      ["Lantana camara", "Parthenium hysterophorus", "Eichhornia crassipes", "Opuntia dillenii"],
      ["लैंटाना कैमरा", "पार्थेनियम हिस्टेरोफोरस", "आइकॉर्निया क्रेसिपेस", "ओपंशिया डिलेनी"],
      1,
      "Zygogramma bicolorata defoliates Parthenium (carrot grass); Neochetina spp. targets Eichhornia; Crocidosema/Teleonemia targets Lantana; Dactylopius targets Opuntia.",
      "ज़ाइगोग्रामा बाइकोलोराटा गाजर घास (Parthenium) का जैविक शत्रु है; नियोचेटिना जलकुंभी और डैक्टाइलोपियस नागफनी का नियंत्रण करते हैं।"),
    q("PDF",
      "Which of the following is a classic 'Mimicry Weed' of transplanted rice during early vegetative stages due to near-identical leaf morphology?",
      "प्रारंभिक वानस्पतिक अवस्था में लगभग समान पत्ती आकारिकी के कारण रोपाई वाले धान का प्रमुख 'नकलची खरपतवार' (Mimicry Weed) कौन सा है?",
      ["Phalaris minor", "Echinochloa crus-galli", "Avena fatua", "Cynodon dactylon"],
      ["फैलारिस माइनर", "इकाइनोक्लोआ क्रस-गैली", "एवेना फैटुआ", "साइनोडॉन डैक्टाइलोन"],
      1,
      "Echinochloa crus-galli (barnyard grass) mimics rice seedlings; Phalaris minor and Avena fatua are mimicry weeds of wheat.",
      "सावां घास (Echinochloa crus-galli) धान का नकलची खरपतवार है, जबकि गेहूँसा और जंगली जई गेहूँ के नकलची खरपतवार हैं।"),
    q("PDF",
      "A weed growing in a cultivated crop field where another crop species was previously grown (e.g., wheat plants emerging in a succeeding chickpea field) is termed:",
      "जब किसी बोई गई फसल के खेत में पिछली फसल के पौधे अनचाहे रूप से उग आएँ (जैसे चने के खेत में गेहूँ के पौधे), तो उन्हें क्या कहा जाता है?",
      ["Rogue weed", "Relative weed", "Absolute weed", "Obligate weed"],
      ["रोग खरपतवार", "सापेक्ष खरपतवार", "निरपेक्ष खरपतवार", "अविकल्पी खरपतवार"],
      1,
      "Relative weeds are other crop species growing out of place (e.g., wheat in chickpea); rogues are off-type plants of the SAME crop species.",
      "दूसरे फसल के पौधे सापेक्ष खरपतवार (Relative weed) कहलाते हैं, जबकि उसी फसल की अन्य किस्म के पौधे रोग (Rogue) कहलाते हैं।"),
    q("PDF",
      "Which herbicide must strictly be applied as Pre-Plant Incorporation (PPI) due to its high volatility and rapid photodecomposition on the soil surface?",
      "उच्च वाष्पशीलता और सूर्य के प्रकाश में तीव्र अपघटन (Photodecomposition) के कारण किस शाकनाशी को सख्ती से बुवाई-पूर्व मृदा मिलावट (PPI) के रूप में देना आवश्यक है?",
      ["Pendimethalin", "Fluchloralin", "Atrazine", "Sulfosulfuron"],
      ["पेंडीमेथालिन", "फ्लूक्लोरालिन", "एट्राज़ीन", "सल्फोसल्फ्यूरॉन"],
      1,
      "Fluchloralin (Basalin) and Trifluralin are dinitroaniline herbicides highly prone to volatilization and photodegradation, requiring immediate soil incorporation (PPI).",
      "फ्लूक्लोरालिन अत्यधिक वाष्पशील व प्रकाश-संवेदनशील है, इसलिए इसे बुवाई से पहले मिट्टी में मिलाना (PPI) आवश्यक होता है।"),
    q("PDF",
      "The critical period of crop–weed competition for most short-duration Kharif field crops (such as maize, soybean, and pulses) generally spans:",
      "अधिकांश कम अवधि की खरीफ फसलों (जैसे मक्का, सोयाबीन और दलहन) के लिए फसल–खरपतवार प्रतिस्पर्धा की क्रांतिक अवधि (Critical Period) सामान्यतः कितनी होती है?",
      ["0–15 DAS", "15–45 DAS", "45–75 DAS", "60–90 DAS"],
      ["0–15 बुवाई के दिन", "15–45 बुवाई के दिन", "45–75 बुवाई के दिन", "60–90 बुवाई के दिन"],
      1,
      "Keeping the field weed-free during the first 1/4th to 1/3rd of crop duration (typically 15–45 DAS) prevents the bulk of economic yield loss.",
      "फसल अवधि के शुरुआती एक-तिहाई हिस्से (15–45 दिन) में खेत को खरपतवार-मुक्त रखने से मुख्य उपज हानि रोकी जा सकती है।"),
    q("PDF",
      "In the HRAC mode-of-action classification, 2,4-D selectively controls broad-leaved weeds in cereal crops primarily by acting as a:",
      "HRAC क्रिया-विधि वर्गीकरण में, 2,4-D अनाज की फसलों में चौड़ी पत्ती वाले खरपतवारों को मुख्यतः किस रूप में कार्य करके नियंत्रित करता है?",
      ["Photosystem II inhibitor", "Synthetic auxin mimic", "ALS enzyme inhibitor", "EPSPS pathway blocker"],
      ["फोटोसिस्टम II अवरोधक", "कृत्रिम ऑक्सिन अनुकारी", "ALS एंजाइम अवरोधक", "EPSPS मार्ग अवरोधक"],
      1,
      "2,4-D is a phenoxy synthetic auxin causing uncontrolled meristematic growth in dicots; Atrazine inhibits PS-II, Sulfosulfuron inhibits ALS, and Glyphosate blocks EPSPS.",
      "2,4-D कृत्रिम ऑक्सिन है जो द्विबीजपत्री में अनियंत्रित वृद्धि से मृत्यु करता है; एट्राज़ीन PS-II और ग्लाइफोसेट EPSPS को रोकता है।"),
    q("PDF",
      "Which bio-herbicide (mycoherbicide) consisting of spores of Colletotrichum gloeosporioides f. sp. aeschynomene is commercially used to control northern jointvetch in rice?",
      "धान में नॉर्दर्न जॉइंटवेच के नियंत्रण हेतु प्रयुक्त 'कोलेटोट्राइकम ग्लोइओस्पोरियोइड्स' बीजाणुओं पर आधारित व्यावसायिक बायो-हर्बिसाइड कौन सा है?",
      ["DeVine", "Collego", "Biomal", "Casst"],
      ["डीवाइन (DeVine)", "कॉलेगो (Collego)", "बायोमाल (Biomal)", "कास्ट (Casst)"],
      1,
      "Collego (Colletotrichum gloeosporioides) controls Aeschynomene in rice/soybean; DeVine (Phytophthora palmivora) controls strangler vine in citrus.",
      "कॉलेगो (Collego) धान में जॉइंटवेच नियंत्रित करता है, जबकि डीवाइन (DeVine) नींबू वर्गीय बागों में स्ट्रैंगलर वाइन के लिए प्रयुक्त होता है।"),
    q("PDF",
      "Which herbicide is recommended as a selective post-emergence spray against isoproturon-resistant Phalaris minor in wheat?",
      "गेहूँ में आइसोप्रोट्यूरॉन-प्रतिरोधी गेहूँसा (Phalaris minor) के प्रभावी नियंत्रण के लिए कौन सा चयनात्मक अंकुरणोत्तर (Post-emergence) शाकनाशी अनुशंसित है?",
      ["2,4-D sodium salt", "Sulfosulfuron", "Alachlor", "Butachlor"],
      ["2,4-डी सोडियम लवण", "सल्फोसल्फ्यूरॉन", "एलाक्लोर", "ब्यूटाक्लोर"],
      1,
      "Sulfosulfuron (25 g a.i./ha) and Clodinafop-propargyl (60 g a.i./ha) at 30–35 DAS effectively control isoproturon-resistant Phalaris minor in wheat.",
      "सल्फोसल्फ्यूरॉन (25 ग्राम/हे) और क्लोडिनाफॉप प्रतिरोधी गेहूँसा के नियंत्रण हेतु 30–35 दिन पर छिड़के जाते हैं।"),
    q("PDF",
      "The world's first documented case of herbicide resistance in India (1992–93) was reported in Phalaris minor against which herbicide?",
      "भारत में शाकनाशी प्रतिरोध (Herbicide Resistance) का पहला प्रलेखित मामला (1992–93) गेहूँसा (Phalaris minor) में किस शाकनाशी के विरुद्ध दर्ज हुआ था?",
      ["Atrazine", "Isoproturon", "Pendimethalin", "Metribuzin"],
      ["एट्राज़ीन", "आइसोप्रोट्यूरॉन", "पेंडीमेथालिन", "मेट्रीब्यूज़िन"],
      1,
      "R.K. Malik and S. Singh (HAU, Hisar) documented isoproturon resistance in Phalaris minor in 1992–93 across Haryana and Punjab.",
      "1992–93 में हरियाणा व पंजाब में गेहूँसा (Phalaris minor) में आइसोप्रोट्यूरॉन के विरुद्ध भारत का पहला शाकनाशी प्रतिरोध दर्ज हुआ।"),
    # 10 New IBPS AFO / CUET PG Level Questions on N03
    q("New",
      "What is the exact commercial quantity of Pendimethalin 30% EC required to apply 1.0 kg active ingredient (a.i.) per hectare over 1.0 hectare?",
      "1.0 हेक्टेयर क्षेत्र में पेंडीमेथालिन की 1.0 किग्रा सक्रिय तत्व (a.i.) मात्रा देने हेतु 30% EC व्यावसायिक उत्पाद की सटीक मात्रा कितनी लगेगी?",
      ["2.50 litres", "3.00 litres", "3.33 litres", "4.00 litres"],
      ["2.50 लीटर", "3.00 लीटर", "3.33 लीटर", "4.00 लीटर"],
      2,
      "Commercial dose = (Recommended a.i. × 100) / % a.i. = (1.0 × 100) / 30 = 3.33 litres/ha.",
      "व्यावसायिक मात्रा = (अनुशंसित सक्रिय तत्व × 100) / % सक्रिय तत्व = (1.0 × 100) / 30 = 3.33 लीटर/हेक्टेयर।"),
    q("New",
      "ICAR–Directorate of Weed Research (DWR), the premier national institute for weed science in India, is headquartered at:",
      "भारत में खरपतवार विज्ञान का प्रमुख राष्ट्रीय संस्थान 'ICAR–खरपतवार अनुसंधान निदेशालय (DWR)' कहाँ स्थित है?",
      ["Karnal, Haryana", "Jabalpur, Madhya Pradesh", "Hyderabad, Telangana", "Bhopal, Madhya Pradesh"],
      ["करनाल, हरियाणा", "जबलपुर, मध्य प्रदेश", "हैदराबाद, तेलंगाना", "भोपाल, मध्य प्रदेश"],
      1,
      "ICAR–DWR is located at Jabalpur (MP); CIAE is at Bhopal (MP), CRIDA at Hyderabad, and CSSRI/IIWBR at Karnal.",
      "ICAR–DWR जबलपुर (मध्य प्रदेश) में स्थित है; CIAE भोपाल में, CRIDA हैदराबाद में और CSSRI करनाल में स्थित है।"),
    q("New",
      "Which aquatic weed is notorious as the 'Terror of Bengal' and is biologically managed using the weevils Neochetina eichhorniae and N. bruchi?",
      "किस जलीय खरपतवार को 'बंगाल का आतंक' (Terror of Bengal) कहा जाता है और जिसका जैविक नियंत्रण नियोचेटिना घुन द्वारा किया जाता है?",
      ["Salvinia molesta", "Eichhornia crassipes", "Hydrilla verticillata", "Typha angustata"],
      ["साल्विनिया मोलेस्टा", "आइकॉर्निया क्रेसिपेस", "हाइड्रिला वर्टिसिलाटा", "टाइफा एंगस्टाटा"],
      1,
      "Eichhornia crassipes (water hyacinth) is controlled by Neochetina weevils; Salvinia molesta (water fern) is controlled by Cyrtobagous salviniae.",
      "जलकुंभी (Eichhornia crassipes) को बंगाल का आतंक कहते हैं और इसे नियोचेटिना घुन से नियंत्रित किया जाता है।"),
    q("New",
      "Given below are two statements on Allelopathy:\nStatement I: Parthenium hysterophorus releases sesquiterpene lactone 'parthenin', inhibiting germination of adjacent crops.\nStatement II: Sunflower residues exhibit zero allelopathic effect on succeeding weed flora.\nChoose the correct option:",
      "एलीलोपैथी (Allelopathy) के संदर्भ में दो कथन दिए गए हैं:\nकथन I: पार्थेनियम हिस्टेरोफोरस 'पार्थेनिन' नामक रसायन छोड़ता है जो निकटवर्ती फसलों का अंकुरण रोकता है।\nकथन II: सूरजमुखी के अवशेषों का आगामी खरपतवारों पर कोई एलीलोपैथिक प्रभाव नहीं होता।\nसही विकल्प चुनें:",
      ["Both Statement I and II are true", "Both Statement I and II are false", "Statement I is true, Statement II is false", "Statement I is false, Statement II is true"],
      ["कथन I और II दोनों सत्य हैं", "कथन I और II दोनों असत्य हैं", "कथन I सत्य है, कथन II असत्य है", "कथन I असत्य है, कथन II सत्य है"],
      2,
      "Parthenium produces parthenin (true), whereas sunflower is strongly allelopathic and suppresses many broadleaf weeds (so Statement II is false).",
      "पार्थेनियम से पार्थेनिन निकलता है (सत्य), जबकि सूरजमुखी में तीव्र एलीलोपैथिक प्रभाव होता है (अतः कथन II असत्य है)।"),
    q("New",
      "Which herbicide is uniquely termed a 'Zero-persistence / Non-residual' foliar herbicide because it gets strongly adsorbed and inactivated upon contact with soil clay?",
      "मृदा क्ले के संपर्क में आते ही तुरंत अधिशोषित व निष्क्रिय हो जाने के कारण किस शाकनाशी को 'शून्य-अवशेष' (Non-residual) पर्ण शाकनाशी कहा जाता है?",
      ["Atrazine", "Paraquat", "Diuron", "Simazine"],
      ["एट्राज़ीन", "पैराक्वाट", "डाइयूरॉन", "सिमाज़ीन"],
      1,
      "Paraquat (bipyridylium cation) binds tightly to negatively charged soil clay colloids, leaving zero biological residual activity in soil.",
      "पैराक्वाट धनावेशित होने के कारण मिट्टी के ऋणावेशित क्ले कणों से तुरंत चिपककर निष्क्रिय हो जाता है।"),
    q("New",
      "The Weed Control Efficiency (WCE %) of a treatment where weed dry matter in unweeded control is 200 g/m² and in treated plot is 40 g/m² equals:",
      "यदि अनियंत्रित प्लॉट में खरपतवार का शुष्क भार 200 ग्रा/वर्ग मी और उपचारित प्लॉट में 40 ग्रा/वर्ग मी हो, तो खरपतवार नियंत्रण दक्षता (WCE %) कितनी होगी?",
      ["60%", "75%", "80%", "85%"],
      ["60%", "75%", "80%", "85%"],
      2,
      "WCE (%) = [(DMC - DMT) / DMC] × 100 = [(200 - 40) / 200] × 100 = 80%.",
      "WCE (%) = [(200 - 40) / 200] × 100 = 80%।"),
    q("New",
      "Which spray nozzle produces a uniform flat fan-shaped spray pattern and is universally recommended for pre-emergence herbicide application?",
      "कौन सा स्प्रे नोज़ल एकसमान चपटा पंखाकार छिड़काव बनाता है और अंकुरण-पूर्व शाकनाशी छिड़काव के लिए सर्वोत्तम माना जाता है?",
      ["Hollow cone nozzle", "Flat fan nozzle", "Solid cone nozzle", "Ultra-low volume disc"],
      ["हॉलो कोन नोज़ल", "फ्लैट फैन नोज़ल", "सॉलिड कोन नोज़ल", "अल्ट्रा-लो वॉल्यूम डिस्क"],
      1,
      "Flat fan and flood jet nozzles deliver large uniform droplets with minimal drift, ideal for soil-applied herbicides; hollow cone nozzles are for insecticides/fungicides.",
      "फ्लैट फैन व फ्लड जेट नोज़ल शाकनाशी हेतु सर्वोत्तम हैं, जबकि हॉलो कोन नोज़ल कीटनाशी व कवकनाशी छिड़काव के लिए उपयुक्त हैं।"),
    q("New",
      "Soil solarization controls annual weed seeds and soil-borne pathogens most effectively when moist soil is mulched during peak summer with:",
      "ग्रीष्म ऋतु के चरम पर नम मिट्टी को किस शीट से ढकने पर मृदा सौरीकरण (Soil Solarization) द्वारा वार्षिक खरपतवार बीज सर्वाधिक प्रभावी ढंग से नष्ट होते हैं?",
      ["Black polyethylene (100 µm)", "Transparent polyethylene (25–50 µm)", "White opaque PVC (150 µm)", "Biodegradable jute mat (200 µm)"],
      ["काली पॉलीथीन (100 माइक्रोन)", "पारदर्शी पॉलीथीन (25–50 माइक्रोन)", "सफेद अपारदर्शी PVC (150 माइक्रोन)", "जूट मैट (200 माइक्रोन)"],
      1,
      "Thin transparent (clear) LDPE film (25–50 µm) transmits maximum short-wave solar radiation and traps long-wave heat via the greenhouse effect, raising topsoil temperature by 8–12 °C.",
      "पतली पारदर्शी पॉलीथीन (25–50 माइक्रोन) अधिकतम सौर विकिरण अंदर जाने देती है और ऊष्मा रोककर मिट्टी का तापमान 8–12 °C बढ़ा देती है।"),
    q("New",
      "Cyperus rotundus (purple nutsedge), ranked among the world's worst weeds, belongs to which botanical family?",
      "विश्व के सबसे हानिकारक खरपतवारों में शामिल मोथा (Cyperus rotundus) किस वानस्पतिक कुल (Family) से संबंधित है?",
      ["Poaceae", "Cyperaceae", "Asteraceae", "Amaranthaceae"],
      ["पोएसी", "साइपेरेसी", "एस्टेरेसी", "अमरैंथेसी"],
      1,
      "Cyperus rotundus is a perennial sedge (solid triangular stem) of family Cyperaceae; grasses belong to Poaceae (hollow cylindrical stem).",
      "मोथा (Cyperus rotundus) साइपेरेसी कुल का बहुवर्षीय सेज है जिसका तना ठोस व त्रिभुजाकार होता है।"),
    q("New",
      "Which herbicide is widely used in maize as a pre-emergence spray (0.5–1.0 kg a.i./ha) because maize rapidly detoxifies it via glutathione conjugation and benzoxazinones?",
      "मक्का में किस अंकुरण-पूर्व शाकनाशी का व्यापक उपयोग होता है क्योंकि मक्का के पौधे इसे ग्लूटाथियोन संयुग्मन द्वारा तेजी से निष्क्रिय (Detoxify) कर देते हैं?",
      ["Butachlor", "Atrazine", "Oxyfluorfen", "Quizalofop"],
      ["ब्यूटाक्लोर", "एट्राज़ीन", "ऑक्सीफ्लुओरफेन", "क्विज़ालोफॉप"],
      1,
      "Maize and sorghum possess high levels of benzoxazinone (DIMBOA) and GST enzymes that rapidly metabolize Atrazine into non-toxic hydroxy-atrazine.",
      "मक्का में उपस्थित एंजाइम एट्राज़ीन को अविषैले रूप में बदल देते हैं, जिससे यह मक्का के लिए पूर्णतः सुरक्षित चयनात्मक शाकनाशी बनता है।"),
]

TEST2B_N04 = [
    q("PDF",
      "At which soil moisture constant is water held at a matric tension of −0.33 bar (−1/3 atm) in medium-textured soils after excess gravitational water has drained?",
      "अतिरिक्त गुरुत्वीय जल के निकल जाने के बाद मध्यम बनावट वाली मृदाओं में −0.33 बार (−1/3 atm) तनाव पर धारित जल किस मृदा नमी स्थिरांक को दर्शाता है?",
      ["Saturation capacity", "Field capacity", "Permanent wilting point", "Hygroscopic coefficient"],
      ["संतृप्ति क्षमता", "क्षेत्र क्षमता (Field Capacity)", "स्थायी म्लानि बिंदु", "आर्द्रताग्राही गुणांक"],
      1,
      "Field Capacity = −0.33 bar (upper limit of available water); Permanent Wilting Point = −15 bar (lower limit); Hygroscopic Coefficient = −31 bar.",
      "क्षेत्र क्षमता −0.33 बार पर, स्थायी म्लानि बिंदु −15 बार पर और आर्द्रताग्राही गुणांक −31 बार पर होता है।"),
    q("PDF",
      "In Wheat, if a farmer has water available for ONLY ONE irrigation during the entire crop season, which growth stage is the most critical for scheduling it?",
      "गेहूँ की फसल में यदि किसान के पास पूरे मौसम में केवल एक सिंचाई के लिए पानी उपलब्ध हो, तो सबसे क्रांतिक अवस्था कौन सी है?",
      ["Crown Root Initiation (CRI)", "Late tillering stage", "Booting / Flowering stage", "Dough maturity stage"],
      ["शीर्ष जड़ बनना (CRI)", "अंतिम कल्ले निकलना", "बाली निकलना / पुष्पन", "दूधिया / आटा अवस्था"],
      0,
      "Crown Root Initiation (CRI, 20–25 DAS) is the single most critical irrigation stage in wheat; missing it causes the steepest grain yield drop.",
      "शीर्ष जड़ अवस्था (CRI, बुवाई के 20–25 दिन बाद) गेहूँ की सबसे महत्वपूर्ण सिंचाई अवस्था है।"),
    q("PDF",
      "Which pressurized irrigation method achieves the highest water application efficiency (~90–95%) and is best suited for wide-spaced orchards, sugarcane, and saline water?",
      "कौन सी दाबयुक्त सिंचाई विधि सर्वाधिक जल उपयोग दक्षता (~90–95%) प्रदान करती है और बागानों, गन्ने व लवणीय जल हेतु सर्वोत्तम है?",
      ["Check basin irrigation", "Furrow irrigation", "Sprinkler irrigation", "Drip (Trickle) irrigation"],
      ["क्यारी विधि सिंचाई", "कूंड (Furrow) सिंचाई", "फव्वारा (Sprinkler) सिंचाई", "टपक (Drip) सिंचाई"],
      3,
      "Drip irrigation delivers water directly to the root zone at low pressure (1–2.5 kg/cm²), saving 40–70% water with 90–95% application efficiency.",
      "टपक (ड्रिप) सिंचाई सीधे जड़ क्षेत्र में बूंद-बूंद जल देती है जिससे 90–95% दक्षता व 40–70% पानी की बचत होती है।"),
    q("PDF",
      "The Tensiometer (Irrometer) reliably measures soil matric potential only up to which upper tension limit before air entry breaks the water column?",
      "टेंसियोमीटर (इरोमीटर) जल स्तंभ टूटने से पहले किस अधिकतम तनाव सीमा तक मृदा मैट्रिक विभव को विश्वसनीय रूप से मापता है?",
      ["0.33 bar", "0.85 bar", "5.00 bar", "15.0 bar"],
      ["0.33 बार", "0.85 बार", "5.00 बार", "15.0 बार"],
      1,
      "Tensiometers work effectively from 0 to 0.85 bar (85 kPa), making them ideal for sandy soils and frequent-irrigation vegetable crops.",
      "टेंसियोमीटर केवल 0 से 0.85 बार तक सटीक कार्य करता है, अतः यह बलुई मिट्टी व सब्जियों की सिंचाई निर्धारण हेतु उपयुक्त है।"),
    q("PDF",
      "In the climatological approach of irrigation scheduling (IW/CPE ratio), if Irrigation Water (IW) depth is 60 mm and the recommended IW/CPE ratio is 0.75, at what Cumulative Pan Evaporation (CPE) should irrigation be applied?",
      "सिंचाई निर्धारण के जलवायु दृष्टिकोण (IW/CPE अनुपात) में यदि सिंचाई जल गहराई (IW) 60 मिमी और अनुशंसित IW/CPE अनुपात 0.75 हो, तो कितने संचयी पैन वाष्पीकरण (CPE) पर सिंचाई करनी चाहिए?",
      ["45 mm", "60 mm", "80 mm", "90 mm"],
      ["45 मिमी", "60 मिमी", "80 मिमी", "90 मिमी"],
      2,
      "CPE = IW / Ratio = 60 / 0.75 = 80 mm. When cumulative USWB Class A pan evaporation reaches 80 mm, 60 mm irrigation is applied.",
      "CPE = IW / अनुपात = 60 / 0.75 = 80 मिमी संचयी वाष्पीकरण होने पर अगली सिंचाई दी जाती है।"),
    q("PDF",
      "Which type of anti-transpirant reduces transpirational water loss by reflecting incident solar radiation and lowering leaf temperature (e.g., Kaolin 5%)?",
      "कौन सा वाष्पोत्सर्जन-रोधी (Anti-transpirant) आपतित सौर विकिरण को परावर्तित कर पत्ती का तापमान घटाकर जल हानि कम करता है (जैसे काओलिन 5%)?",
      ["Stomatal closing type", "Film-forming type", "Reflectant type", "Growth retardant type"],
      ["रंध्र बंद करने वाला", "फिल्म बनाने वाला", "परावर्तक प्रकार (Reflectant)", "वृद्धि अवरोधक प्रकार"],
      2,
      "Kaolin (5%) is a reflectant; PMA and Atrazine are stomatal closing; Mobil leaf/hexadecanol are film-forming; Cycocel (CCC) is a growth retardant.",
      "काओलिन परावर्तक (Reflectant) है; PMA/एट्राज़ीन रंध्र बंद करने वाले, हेक्साडेकेनॉल फिल्म बनाने वाले और CCC वृद्धि अवरोधक हैं।"),
    q("PDF",
      "Under the IW/CPE ratio method, which crop generally requires the HIGHEST IW/CPE ratio (1.20) due to its shallow root system and high moisture sensitivity?",
      "IW/CPE अनुपात विधि में उथली जड़ प्रणाली और उच्च नमी संवेदनशीलता के कारण किस फसल को सर्वाधिक IW/CPE अनुपात (1.20) की आवश्यकता होती है?",
      ["Safflower", "Chickpea", "Rice", "Sorghum"],
      ["कुसुम", "चना", "धान", "ज्वार"],
      2,
      "Rice requires the highest IW/CPE ratio (1.20), wheat/maize ~0.8–0.9, chickpea ~0.4–0.6, and safflower the lowest (~0.4).",
      "धान को सर्वाधिक IW/CPE अनुपात (1.20) चाहिए, गेहूँ को ~0.9 और कुसुम को सबसे कम (~0.4) की आवश्यकता होती है।"),
    q("PDF",
      "Water Use Efficiency (WUE) of a crop expressed as Crop Water Use Efficiency (CWUE) is mathematically defined as:",
      "किसी फसल की 'फसल जल उपयोग दक्षता' (Crop Water Use Efficiency, CWUE) को गणितीय रूप से कैसे परिभाषित किया जाता है?",
      ["Economic Yield / Evapotranspiration (Y / ET)", "Economic Yield / Total Water Applied (Y / WR)", "Evapotranspiration / Economic Yield (ET / Y)", "Total Biomass / Rainfall Received (B / R)"],
      ["आर्थिक उपज / वाष्पोत्सर्जन (Y / ET)", "आर्थिक उपज / कुल प्रयुक्त जल (Y / WR)", "वाष्पोत्सर्जन / आर्थिक उपज (ET / Y)", "कुल जैवभार / प्राप्त वर्षा (B / R)"],
      0,
      "Crop WUE = Y / ET (kg/ha-mm), whereas Field WUE = Y / WR (where WR = ET + deep percolation + seepage losses).",
      "फसल WUE = Y / ET होती है, जबकि क्षेत्र (Field) WUE = Y / WR (कुल प्रयुक्त जल) होती है।"),
    q("PDF",
      "Which crop exhibits the HIGHEST total water requirement (mm) among major Indian field crops, while which has the highest Water Use Efficiency (kg/ha-mm)?",
      "भारत की प्रमुख फसलों में किसकी कुल जल माँग (mm) सर्वाधिक है और किसकी जल उपयोग दक्षता (WUE) सर्वाधिक होती है?",
      ["Rice; Finger millet", "Sugarcane; Finger millet", "Sugarcane; Rice", "Banana; Wheat"],
      ["धान; रागी (Finger millet)", "गन्ना; रागी (Finger millet)", "गन्ना; धान", "केला; गेहूँ"],
      1,
      "Sugarcane has the highest total water requirement (1500–2500 mm), while Finger millet (Ragi, ~13.4 kg/ha-mm) has the highest WUE and Rice (~3.7) the lowest.",
      "गन्ने की कुल जल माँग सर्वाधिक (1500–2500 मिमी) है, जबकि रागी (Finger millet) की जल उपयोग दक्षता सर्वाधिक (~13.4) होती है।"),
    q("PDF",
      "To determine the actual evapotranspiration and water requirement of lowland rice under field conditions, which specialized method is employed?",
      "खेत की परिस्थितियों में निचले धान के वास्तविक वाष्पोत्सर्जन और जल माँग को मापने के लिए किस विशिष्ट तकनीक का उपयोग किया जाता है?",
      ["Parshall flume method", "Drum culture technique", "Gypsum block method", "Neutron probe method"],
      ["पार्शल फ्लूम विधि", "ड्रम कल्चर तकनीक", "जिप्सम ब्लॉक विधि", "न्यूट्रॉन प्रोब विधि"],
      1,
      "The Drum Culture Technique (Dastane et al., 1966) uses three embedded metallic drums in paddy fields to partition ET, percolation, and effective rainfall.",
      "ड्रम कल्चर तकनीक (दस्ताने, 1966) द्वारा धान के खेत में वाष्पोत्सर्जन, रिसाव और प्रभावी वर्षा का सटीक मापन किया जाता है।"),
    # 10 New IBPS AFO / CUET PG Level Questions on N04
    q("New",
      "Which surface irrigation method is most suitable for undulating topography and light sandy soils where surface flooding causes excessive deep percolation?",
      "ऊबड़-खाबड़ स्थलाकृति और हल्की बलुई मृदाओं में, जहाँ सतही सिंचाई से अत्यधिक रिसाव हानि होती है, कौन सी सिंचाई विधि सर्वाधिक उपयुक्त है?",
      ["Border strip method", "Check basin method", "Sprinkler irrigation", "Surge flow irrigation"],
      ["बॉर्डर स्ट्रिप विधि", "क्यारी (Check Basin) विधि", "फव्वारा (Sprinkler) सिंचाई", "सर्ज फ्लो सिंचाई"],
      2,
      "Sprinkler irrigation suits undulating terrain and high-infiltration sandy soils without requiring costly land levelling, saving 30–50% water.",
      "फव्वारा (स्प्रिंकलर) सिंचाई ऊबड़-खाबड़ भूमि और बलुई मिट्टी में बिना समतलीकरण के 30–50% पानी बचाती है।"),
    q("New",
      "In furrow-irrigated crops, one hectare-centimetre (1 ha-cm) of irrigation water is exactly equivalent to what volume of water?",
      "सिंचाई मापन में एक हेक्टेयर-सेंटीमीटर (1 ha-cm) जल की मात्रा कितने लीटर के ठीक बराबर होती है?",
      ["10,000 litres", "1,00,000 litres", "10,00,000 litres", "28,300 litres"],
      ["10,000 लीटर", "1,00,000 लीटर", "10,00,000 लीटर", "28,300 लीटर"],
      1,
      "1 ha = 10,000 m²; 1 cm = 0.01 m; Volume = 10,000 × 0.01 = 100 m³ = 1,00,000 litres (1 ha-mm = 10,000 L; 1 ha-m = 10^7 L).",
      "1 हेक्टेयर-सेमी = 100 घन मीटर = 1,00,000 लीटर (1 हेक्टेयर-मिमी = 10,000 लीटर)।"),
    q("New",
      "Which of the following is a 'Stomatal Closing' type anti-transpirant commonly tested in dryland stress physiology?",
      "शुष्क भूमि तनाव कार्यिकी में सामान्यतः परीक्षित 'रंध्र बंद करने वाला' (Stomatal Closing) वाष्पोत्सर्जन-रोधी कौन सा है?",
      ["Kaolin (5%)", "PMA (10⁻⁴ M)", "Hexadecanol", "Cycocel (CCC)"],
      ["काओलिन (5%)", "PMA (10⁻⁴ M)", "हेक्साडेकेनॉल", "साइकोसेल (CCC)"],
      1,
      "PMA (10^-4 M), ABA, and low-dose Atrazine induce partial stomatal closure; Kaolin is a reflectant, Hexadecanol is film-forming, and CCC is a growth retardant.",
      "PMA और ABA रंध्र बंद करने वाले वाष्पोत्सर्जन-रोधी हैं; काओलिन परावर्तक, हेक्साडेकेनॉल फिल्म-निर्माता और CCC वृद्धि अवरोधक है।"),
    q("New",
      "Which water-measuring device is specifically designed to measure open-channel irrigation flow under submerged conditions with minimal head loss?",
      "कम दाब-हानि (Minimal Head Loss) के साथ खुले चैनल में सिंचाई जल प्रवाह मापने के लिए कौन सा उपकरण विशेष रूप से डिज़ाइन किया गया है?",
      ["V-notch weir", "Parshall flume", "Orifice plate", "Piezometer tube"],
      ["V-नॉच वियर", "पार्शल फ्लूम", "ऑरिफिस प्लेट", "पीज़ोमीटर ट्यूब"],
      1,
      "Parshall flume measures open-channel discharge accurately even with silt-laden water and flat slopes where weirs fail due to head loss.",
      "पार्शल फ्लूम गाद युक्त जल और समतल ढलान वाले खुले चैनलों में न्यूनतम दाब हानि के साथ सटीक प्रवाह मापता है।"),
    q("New",
      "In the FAO classification of irrigation water salinity, water with Electrical Conductivity (EC) between 0.75 and 2.25 dS/m falls under which salinity class?",
      "सिंचाई जल लवणता के वर्गीकरण में 0.75 से 2.25 dS/m विद्युत चालकता (EC) वाला जल किस लवणता वर्ग में आता है?",
      ["C1 (Low salinity)", "C2 (Medium salinity)", "C3 (High salinity)", "C4 (Very high salinity)"],
      ["C1 (निम्न लवणता)", "C2 (मध्यम लवणता)", "C3 (उच्च लवणता)", "C4 (अत्यधिक उच्च लवणता)"],
      2,
      "USSL salinity classes: C1 (<0.25), C2 (0.25–0.75), C3 (0.75–2.25 dS/m — High salinity), and C4 (>2.25 dS/m — Very high salinity).",
      "USSL वर्गीकरण: C1 (<0.25), C2 (0.25–0.75), C3 (0.75–2.25 dS/m — उच्च लवणता) और C4 (>2.25 dS/m)।"),
    q("New",
      "The Residual Sodium Carbonate (RSC) value of irrigation water is considered SAFE for agricultural use without causing sodicity hazard when it is:",
      "सिंचाई जल का अवशिष्ट सोडियम कार्बोनेट (RSC) मान क्षारीयता (Sodicity) के खतरे के बिना कृषि उपयोग के लिए कब सुरक्षित माना जाता है?",
      ["Less than 1.25 meq/L", "Between 1.25 and 2.50 meq/L", "Between 2.50 and 4.00 meq/L", "More than 4.00 meq/L"],
      ["1.25 meq/L से कम", "1.25 से 2.50 meq/L के बीच", "2.50 से 4.00 meq/L के बीच", "4.00 meq/L से अधिक"],
      0,
      "RSC = (CO3 + HCO3) − (Ca + Mg). Safe: <1.25 meq/L; Marginal: 1.25–2.50 meq/L; Unsuitable: >2.50 meq/L.",
      "RSC <1.25 meq/L सुरक्षित, 1.25–2.50 सीमांत और >2.50 meq/L सिंचाई हेतु अनुपयुक्त माना जाता है।"),
    q("New",
      "For effective drainage of waterlogged heavy clay soils where open ditches interfere with farm machinery, which drainage system is preferred?",
      "जलभराव वाली भारी चिकनी मृदाओं में, जहाँ खुली नालियाँ कृषि यंत्रों के संचालन में बाधा डालती हैं, कौन सी जल निकास प्रणाली उपयुक्त होती है?",
      ["Random ditch drainage", "Sub-surface tile drainage", "Bedding surface drainage", "Contour furrow drainage"],
      ["रैंडम खाई जल निकास", "भूमिगत टाइल जल निकास", "बेडिंग सतही जल निकास", "समोच्च कूंड जल निकास"],
      1,
      "Sub-surface tile/pipe drainage lowers the perched water table below the root zone without wasting cultivable surface area or blocking tractors.",
      "भूमिगत टाइल जल निकास कृषि योग्य सतह बर्बाद किए बिना और मशीनों में बाधा डाले बिना जल स्तर को नीचे लाता है।"),
    q("New",
      "Which in-situ moisture conservation practice developed by ICRISAT is most recommended for deep Vertisols (black cotton soils) in semi-arid India?",
      "अर्ध-शुष्क भारत की गहरी काली मृदाओं (Vertisols) के लिए ICRISAT द्वारा विकसित कौन सी स्व-स्थाने नमी संरक्षण तकनीक सर्वाधिक अनुशंसित है?",
      ["Broad Bed and Furrow (BBF)", "Scooping and pitting", "Zingg conservation bench", "Tied ridging in sand"],
      ["चौड़ी क्यारी एवं कूंड (BBF)", "स्कूपिंग एवं पिटिंग", "ज़िंग संरक्षण बेंच", "बलुई मिट्टी में टाइड रिजिंग"],
      0,
      "Broad Bed and Furrow (BBF, 120–150 cm bed + 30 cm furrow) improves both in-situ rainwater infiltration and safe drainage of excess runoff in heavy Vertisols.",
      "ICRISAT द्वारा विकसित चौड़ी क्यारी एवं कूंड (BBF) प्रणाली काली मिट्टी में नमी संरक्षण और अतिरिक्त जल निकास दोनों करती है।"),
    q("New",
      "In the FAO Penman–Monteith equation for Reference Evapotranspiration (ET₀), what is the assumed height of the hypothetical reference grass crop?",
      "संदर्भ वाष्पोत्सर्जन (ET₀) के FAO पेनमैन-मॉन्टीथ समीकरण में काल्पनिक संदर्भ घास फसल की मानक ऊँचाई कितनी मानी गई है?",
      ["0.08 m", "0.12 m", "0.25 m", "0.50 m"],
      ["0.08 मीटर", "0.12 मीटर", "0.25 मीटर", "0.50 मीटर"],
      1,
      "FAO-56 Penman–Monteith defines the reference crop with height = 0.12 m, fixed surface resistance = 70 s/m, and albedo = 0.23.",
      "FAO-56 पेनमैन-मॉन्टीथ में संदर्भ घास की ऊँचाई 0.12 मीटर, सतही प्रतिरोध 70 s/m और एल्बिडो 0.23 माना गया है।"),
    q("New",
      "During a severe mid-season drought in dryland agriculture, which agronomic contingency measure is LEAST effective for saving a standing crop?",
      "शुष्क भूमि कृषि में मध्य-मौसम सूखे (Mid-season Drought) के दौरान खड़ी फसल बचाने हेतु कौन सा आकस्मिक उपाय सबसे कम प्रभावी है?",
      ["Thinning plant population", "Dust / straw mulching", "Foliar spray of 2% KCl", "Heavy top-dressing of urea"],
      ["पौधों की संख्या कम करना", "मृदा / पलवार मल्चिंग", "2% KCl का पर्णीय छिड़काव", "यूरिया की भारी टॉप-ड्रेसिंग"],
      3,
      "Heavy urea top-dressing during drought accelerates vegetative water demand and causes osmotic scorching; thinning, mulching, and KCl/Kaolin sprays conserve moisture.",
      "सूखे में यूरिया की भारी टॉप-ड्रेसिंग से पत्तियों में जल की माँग व झुलसन बढ़ती है, जबकि विरलीकरण, मल्चिंग व KCl छिड़काव नमी बचाते हैं।"),
]

TEST2C_COMBINED = [dict(x, source_type="Combined_N03_N04") for x in (TEST2A_N03[:12] + TEST2B_N04[:13])]

TEST2A_N03 = balance_answer_positions(TEST2A_N03)
TEST2B_N04 = balance_answer_positions(TEST2B_N04)
TEST2C_COMBINED = balance_answer_positions(TEST2C_COMBINED)

packages = [
    ("day02_test1", "Day 2 · Test 2A: N03 Weed Classification & Integrated Weed Management", TEST2A_N03, 20 * 60),
    ("day02_test2", "Day 2 · Test 2B: N04 Irrigation Methods, Water Management & Dryland Agriculture", TEST2B_N04, 20 * 60),
    ("day02_test3", "Day 2 · Test 2C: Combined Revision (N03 + N04)", TEST2C_COMBINED, 25 * 60),
]

for slug, title, qs, dur in packages:
    ok, issues = audit_mcq_set(qs, slug)
    dist = {k: sum(1 for x in qs if x["a"] == k) for k in range(4)}
    print(f"AUDIT {slug} ({len(qs)} Qs) | Dist={dist} | PASS={ok}")
    if not ok:
        for iss in issues:
            print("  ISSUE:", iss)
        raise SystemExit(f"Quality gate failed on {slug}")

    tjson = os.path.join(TESTS_DIR, f"{slug}.json")
    thtml = os.path.join(HTML_DIR, f"{slug}.html")
    with open(tjson, "w", encoding="utf-8") as f:
        json.dump({"slug": slug, "title": title, "day": 2, "duration_seconds": dur, "questions": qs}, f, indent=2, ensure_ascii=False)
    generate_bilingual_cbt_html(title=title, questions=qs, duration_seconds=dur, output_path=thtml)
    print(f"BUILT {slug}: {len(qs)} Qs -> {os.path.getsize(thtml):,} bytes")

# Append Day 2 to master_question_bank.json
bank_path = os.path.join(REPO, "content", "master_question_bank.json")
with open(bank_path, "r", encoding="utf-8") as f:
    bank = json.load(f)
existing = [x for x in bank["questions"] if x["day"] != 2]
qid = len(existing) + 1
for slug, _, qs, _ in packages:
    for item in qs:
        existing.append({
            "q_id": f"AQW-D02-{qid:04d}",
            "day": 2,
            "phase": "Phase 1: Core Syllabus",
            "test_slot": slug,
            "note_id": "N03" if slug == "day02_test1" else ("N04" if slug == "day02_test2" else "N03+N04"),
            "subject": "Agronomy",
            "source_type": item["source_type"],
            "qe": item["qe"], "qh": item["qh"], "oe": item["oe"], "oh": item["oh"],
            "a": item["a"], "ee": item["ee"], "eh": item["eh"],
        })
        qid += 1
with open(bank_path, "w", encoding="utf-8") as f:
    json.dump({"total_questions": len(existing), "questions": existing}, f, indent=2, ensure_ascii=False)
print(f"UPDATED master_question_bank.json -> {len(existing)} total Qs (Days 1–2)")
