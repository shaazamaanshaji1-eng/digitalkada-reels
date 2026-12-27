# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apt188', 'nri_business', 'A', 'gulfoffice', '3 കാര്യം: ആപ്പ് തുടങ്ങും മുൻപ് അറിയുക', [('A', 'wide', 'ആസിഫേ, ആപ്പ് തുടങ്ങും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യം എന്തൊക്കെയാണ്?'), ('V', 'V', 'ഷഹാനേ, ആദ്യം കസ്റ്റമർ ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യുമോ എന്ന് പരിശോധിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ആൻഡ്രോയിഡ്, ഐഫോൺ സ്റ്റോറുകളിലെ വ്യത്യസ്ത രജിസ്ട്രേഷൻ രീതികൾ അറിയുക.'), ('V', 'V', 'മൂന്നാമതായി പുതിയ ഫോൺ വേർഷനുകൾക്കനുസരിച്ച് ആപ്പ് അപ്ഡേറ്റ് ചെയ്യേണ്ടി വരും.'), ('A', 'wide', 'വളരെ വ്യക്തമായ വിവരങ്ങൾ.')],
 'ആപ്പ് തുടങ്ങും മുൻപ്\nഈ മൂന്ന് കാര്യം ഓർക്കുക', topics.CTAS['app'][0], theme='tip',
 cap_ml='ബിസിനസിനായി ആപ്പ് തുടങ്ങും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ആപ്പ് നിർമ്മാണവും സ്റ്റോർ റിലീസും എങ്ങനെ പ്ലേസ് ചെയ്യാം?',
 cap_en='What are the three main things to know before starting an app for your business? How to plan app development and store release?',
 cap_mg='Business-inayi app thudangum munpu arinjirikkenda moondru pradhana karyangal enthenkilum? App nirmanavum store release-um enganeyanu?')
