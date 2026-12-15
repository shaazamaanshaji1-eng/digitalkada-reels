# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd033', 'startup', 'B', 'gulfoffice', 'ഐഫോണിൽ ഇത് വർക്ക് ചെയ്യുമോ?', [('A', 'wide', 'ആസിഫേ, ഞങ്ങൾ ചെയ്യുന്ന പുതിയ സംരംഭത്തിന് ഐഫോണിലും സപ്പോർട്ട് വേണം.'), ('V', 'V', 'ഷഹാനേ, ഐഫോണിലും ഹോം സ്ക്രീനിൽ ഇൻസ്റ്റാൾ ചെയ്യാൻ സാധിക്കും.'), ('A', 'A', 'അപ്പോൾ ആൻഡ്രോയിഡിലെ പോലെ തന്നെ കിട്ടുമോ?'), ('V', 'wide', 'കുറച്ചു വ്യത്യാസങ്ങൾ ഉണ്ട്, എങ്കിലും പല ഫീച്ചറുകളും കിട്ടും.'), ('V', 'V', 'പ്ലേ സ്റ്റോർ അനുമതിക്കായി കാത്തിരിക്കേണ്ടി വരില്ലെന്നതാണ് മെച്ചം.'), ('A', 'wide', 'അത് സമയം ലാഭിക്കാൻ നല്ലതാണ്.')],
 'ഐഫോണിലും\nപ്രവർത്തിക്കും ഈ വഴി.', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഐഫോണിൽ ഈ സാങ്കേതികവിദ്യ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് നോക്കൂ. പുതിയ സംരംഭങ്ങൾ തുടങ്ങുന്നവർ ഇത് അറിഞ്ഞിരിക്കണം. പിഡബ്ല്യുഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='See how this works on iPhones. Essential for new startups and businesses. Comment PWA to know more.',
 cap_mg='iPhone-il ithu engane work cheyyunnu ennu nookku. Startups thudangunnavarkku ithu romba helpful aanu. Comment cheyyoo.')
