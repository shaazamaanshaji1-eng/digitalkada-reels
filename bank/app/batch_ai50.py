# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apt237', 'clinic', 'A', 'cafe', '3 കാര്യം: ആപ്പ് ചെയ്യുമ്പോൾ അറിയേണ്ടത്', [('A', 'wide', 'റോഷാ, ക്ലിനിക്കിനായി ആപ്പ് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് പ്രധാന 3 കാര്യം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം കസ്റ്റമർക്ക് ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യാൻ താൽപ്പര്യമുണ്ടോ എന്ന് നോക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ആൻഡ്രോയിഡ്, ഐഫോൺ സ്റ്റോറുകളിലെ വ്യത്യസ്ത റിവ്യൂ പ്രക്രിയകൾ അറിയുക.'), ('V', 'V', 'മൊബൈൽ ഒഎസ് അപ്ഡേറ്റുകൾ വരുമ്പോൾ ആപ്പും പുതുക്കേണ്ടി വരും.'), ('A', 'wide', 'ഇതിന്റെ ബജറ്റ് എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?')],
 'ആപ്പ് നിർമ്മാണ ചെലവ്\nഫീച്ചറുകളെ ആശ്രയിച്ചിരിക്കുന്നു.', topics.CTAS['app'][0], theme='tip',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് കസ്റ്റമർ ആവശ്യം, സ്റ്റോർ റിവ്യൂ, അപ്ഡേറ്റുകൾ എന്നിവ അറിഞ്ഞിരിക്കുക.\n\nഈ വിവരങ്ങൾ ഉപകാരപ്രദമായോ?',
 cap_en='Know customer needs, store reviews, and update needs before building an app.\n\nWas this information useful?',
 cap_mg='App nirmikkum munpu customer aavasyam, store review, updates enniva arinjirikkuka.')
