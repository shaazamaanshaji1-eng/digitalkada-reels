# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd184', 'delivery_business', 'B', 'teashop', 'ഐഫോൺ ആപ്പ് ചെയ്യാൻ എന്ത് വേണം?', [('A', 'wide', 'വിഷ്ണൂ, ഐഫോൺ ആപ്പ് ചെയ്യാനും പ്ലേ സ്റ്റോർ പോലെ വേണോ?'), ('V', 'V', 'അനൂ, ആപ്പിൾ സ്റ്റോറിന് പ്രത്യേക വാർഷിക മെമ്പർഷിപ്പ് ഉണ്ട്.'), ('A', 'A', 'അതൊരു തവണ എടുത്താൽ മതിയോ?'), ('V', 'wide', 'അല്ല, വർഷാവർഷം അത് പുതുക്കേണ്ടി വരും.'), ('V', 'V', 'രണ്ട് സ്റ്റോറുകളുടെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്.'), ('A', 'wide', 'ഇതുകൂടി മുൻകൂട്ടി അറിഞ്ഞിരിക്കണം അല്ലേ?')],
 'സ്റ്റോറുകളുടെ നിയമങ്ങൾ\nമനസ്സിലാക്കി ചെയ്യുക.', topics.CTAS['app'][0], theme='new',
 cap_ml='ഐഫോൺ ആപ്പുകൾ ആപ്പ് സ്റ്റോറിൽ പബ്ലിഷ് ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട നിയമങ്ങൾ. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കായി ഇത് പങ്കുവെക്കൂ.',
 cap_en='Rules to know when publishing iPhone apps on the App Store. Share this with your friends.',
 cap_mg='iPhone app-ukal app store-il publish cheyyumbol arinjirikkanulla niyamangal. Ith pankuvekku.')

