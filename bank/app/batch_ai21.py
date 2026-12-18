# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd096', 'startup_founder', 'B', 'shop', 'പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഇടാൻ?', [('A', 'wide', 'സുരേഷേ, പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഇടാൻ എന്ത് വേണം?'), ('V', 'V', 'ബിനൂ, ഡെവലപ്പർ അക്കൗണ്ടും ലോഗിൻ ക്രെഡൻഷ്യലുകളും വേണം'), ('A', 'A', 'ആപ്പ് അപ്ഡേറ്റ് ചെയ്യാൻ എല്ലാവരും തയ്യാറാണോ?'), ('V', 'wide', 'അല്ല, പുതിയ ഫോൺ വേർഷനുകൾക്ക് അപ്ഡേറ്റ് അത്യാവശ്യമാണ്'), ('V', 'V', 'അപ്ഡേറ്റ് ഇല്ലെങ്കിൽ ഉപയോക്താക്കൾ പിന്നെ ഉപയോഗിക്കില്ല'), ('A', 'wide', 'അപ്പോൾ അക്കൗണ്ട് കാര്യങ്ങൾ വേണ്ടിയെടുക്കണം')],
 'അക്കൗണ്ട് കെട്ടുക\nഅപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['app'][0], theme='new',
 cap_ml='പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഇടാൻ എന്തൊക്കെ വേണം? ഡെവലപ്പർ അക്കൗണ്ടും അപ്ഡേറ്റുകളും അത്യാവശ്യമാണ്. നിങ്ങളുടെ ആപ്പ് അപ്ഡേറ്റ് ചെയ്യുന്നുണ്ടോ?',
 cap_en='What is needed to put an app on the Play Store? Developer account and updates are essential. Is your app being updated regularly?',
 cap_mg='Play Storeil app idaan enthu veynno? Developer account update vishesham. App update cheyyunnaano?')

