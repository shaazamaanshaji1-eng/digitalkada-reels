# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd132', 'clinic', 'A', 'office', 'ഐഫോൺ ആപ്പ് ചെയ്യാൻ\nപ്രത്യേകം എന്ത് വേണം?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിന് വേണ്ടി ഐഫോൺ ആപ്പ് ചെയ്യുമ്പോൾ ആൻഡ്രോയിഡിനെക്കാൾ മാറ്റമുണ്ടോ?'), ('V', 'V', 'നേഹേ, ഉണ്ട്, ആപ്പിൾ ഡെവലപ്പർ മെമ്പർഷിപ്പ് വർഷാവർഷം പുതുക്കേണ്ടി വരും.'), ('A', 'A', 'അപ്പോൾ പ്ലേ സ്റ്റോർ പോലെ ഒരു തവണ ചെയ്താൽ പോരേ?'), ('V', 'wide', 'പോരാ, ആപ്പിളിന്റെ റിവ്യൂ പ്രോസസ്സ് വളരെ കർക്കശമാണ്, നിയമങ്ങൾ പാലിക്കണം.'), ('V', 'V', 'ഡിസൈനിലും ക്വാളിറ്റിയിലും ആപ്പിൾ വിട്ടുവീഴ്ച ചെയ്യില്ല.'), ('A', 'wide', 'ഐഫോൺ ആപ്പുകൾക്ക് കൂടുതൽ ശ്രദ്ധ വേണമെന്ന് മനസ്സിലായി.')],
 'ആപ്പിൾ സ്റ്റോറിൽ\nനിബന്ധനകൾ കൂടുതലാണ്', topics.CTAS['app'][0], theme='new',
 cap_ml='ഐഫോൺ ആപ്പുകൾ നിർമ്മിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ആപ്പിൾ സ്റ്റോർ മെമ്പർഷിപ്പും റിവ്യൂ നിയമങ്ങളും ആൻഡ്രോയിഡിൽ നിന്നും വ്യത്യസ്തമാണ്. നിങ്ങളുടെ ബിസിനസിന് ഐഫോൺ ആപ്പ് വേണോ?',
 cap_en='Building an iPhone app for your business? Learn about Apple Developer membership and strict review guidelines.',
 cap_mg='iPhone app nirmanathil sradhikenda karyangal. Apple Store rules and membership details.')
