# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd252', 'nri_business', 'A', 'gulfoffice', 'ഗൾഫിലെ ബിസിനസിന് ആപ്പ് വേണമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ ബിസിനസിന് ആപ്പ് നിർബന്ധമാണോ?'), ('V', 'V', 'ഷഹാനേ, എല്ലാവർക്കും ആപ്പ് വേണമെന്നില്ല, ആവശ്യകത നോക്കുക.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഇത് തീരുമാനിക്കേണ്ടത്?'), ('V', 'wide', 'കസ്റ്റമർ ആപ്പ് ഡൗൺലോഡ് ചെയ്യുമോ എന്ന് ചിന്തിക്കുക.'), ('V', 'V', 'വെബ്സൈറ്റ് മതിയെങ്കിൽ അതാണ് നല്ലത്.'), ('A', 'wide', 'ഞാൻ ആദ്യം വെബ്സൈറ്റ് നോക്കാം.')],
 'ആവശ്യം തിരിച്ചറിഞ്ഞ്\nതീരുമാനങ്ങൾ എടുക്കുക', topics.CTAS['app'][0], theme='new',
 cap_ml='ഗൾഫിലെ ചെറിയ ബിസിനസുകൾക്ക് ആപ്പ് തന്നെ വേണമെന്നില്ല. കസ്റ്റമർ ആവശ്യകത നോക്കി വെബ്സൈറ്റോ ആപ്പോ തിരഞ്ഞെടുക്കാം. നിങ്ങൾ ഏതാണ് തിരഞ്ഞെടുത്തത്?',
 cap_en='Gulf businesses may not always need an app. Choose between a website and an app based on customer needs. What did you choose?',
 cap_mg='Gulfilulla small businessinapp thanne venamennilla. Customer aavashyam noki websiteo appo theredukkam. Ningal ethaanu therinjeduppathu?')
