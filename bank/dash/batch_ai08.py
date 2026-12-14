# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbt044', 'trader', 'B', 'shop', '3 കാര്യം: ദിവസവും നോക്കേണ്ട കണക്കുകൾ', [('A', 'wide', 'സുരേഷേ, വ്യാപാരത്തിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.'), ('V', 'V', 'ബിനൂ, ഏതൊക്കെ കണക്കുകൾ ആണ് നോക്കേണ്ടത്?'), ('A', 'A', 'വിൽപനയും സ്റ്റോക്കും ചെലവും കൃത്യം.'), ('V', 'wide', 'ഇത് അറിഞ്ഞാൽ കാര്യങ്ങൾ എളുപ്പമാണ്.')],
 'കണക്കുകൾ കയ്യിൽ\nഉണ്ടാകണം വേഗത്തിൽ', topics.CTAS['dash'][0], theme='tip',
 cap_ml='ദിവസവും നോക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? വ്യാപാരികൾ അറിഞ്ഞിരിക്കേണ്ട വിവരങ്ങൾ. ഈ ഷോർട്ട്സ് പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the three main things to check daily? Information traders must know. Send this short to someone starting a business.',
 cap_mg='3 karyam: divasavum nokkenda kanakukal enthokke? Traders ariyanulla vivarangal. Indu puthiya business thudangunnavarkku send cheyyu.')
