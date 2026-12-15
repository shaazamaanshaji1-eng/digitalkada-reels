# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd037', 'service_business', 'A', 'home', 'പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ ആപ്പോ?', [('A', 'wide', 'അരുണേ, സേവനങ്ങൾ നൽകുന്ന ബിസിനസിന് ആപ്പ് ഉണ്ടാക്കുമ്പോൾ സ്റ്റോർ അപ്രൂവൽ വൈകുമോ?'), ('V', 'V', 'സ്നേഹേ, പിഡബ്ല്യുഎ ആണെങ്കിൽ അപ്രൂവൽ കാത്തുനിൽക്കേണ്ട. വെബ്സൈറ്റ് ലിങ്ക് വഴി ഉടൻ ഉപയോക്താക്കൾക്ക് നൽകാം.'), ('A', 'A', 'ഫോണിൽ ആപ്പ് പോലെയൊക്കെ കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും. ഹോം സ്ക്രീനിൽ ഐക്കൺ വരും, ഫുൾ സ്ക്രീനിൽ ആപ്പ് പോലെ തുറക്കുകയും ചെയ്യും.'), ('V', 'V', 'അപ്\u200cഡേഷനുകൾ വരുത്തുമ്പോഴും യൂസർമാർ വീണ്ടും ഡൗൺലോഡ് ചെയ്യേണ്ടതില്ല.'), ('A', 'wide', 'എങ്കിൽ വേഗത്തിൽ ബിസിനസ് തുടങ്ങാൻ ഇതാണ് നല്ലത്.')],
 'അപ്രൂവൽ കാക്കാതെ\nപെട്ടെന്ന് ഇൻസ്റ്റാൾ ചെയ്യാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോറിലെ പ്രോസസുകൾ ഇല്ലാതെ തന്നെ മൊബൈൽ ആപ്പിന്റെ അനുഭവം നൽകാൻ പിഡബ്ല്യുഎ സാധ്യമാക്കുന്നു. പുതിയ ബിസിനസുകൾക്കും സർവീസ് സ്ഥാപനങ്ങൾക്കും ഇത് സൗകര്യമാണ്. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Skip store approval delays with PWA. Get your service business app-like experience directly through the web browser. Got questions about setting it up?',
 cap_mg='Play Store approval illaathe thanne mobile app anubhavam nalkaan PWA saadhyamaakkunnu. Puthiya businessukalkkum service sthaapanangalkkum ithu saukaryamaan. Samshayangal undo?')
