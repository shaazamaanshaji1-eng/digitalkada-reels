# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd066', 'nri_business', 'A', 'gulfoffice', 'ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ എളുപ്പമാണോ?', [('A', 'wide', 'ആസിഫേ, ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ എളുപ്പമാണോ?'), ('V', 'V', 'ഷഹാനേ, കോഡ് എഴുതിയ ശേഷം മാറ്റാൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'അപ്പൊ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ആദ്യം തന്നെ ഡിസൈൻ കണ്ട് ഉറപ്പിക്കണം.'), ('V', 'V', 'പ്രോജക്റ്റിന് അനുസരിച്ച് സമയവും മാറും.'), ('A', 'wide', 'ശരി, ഞാൻ ഇത് ടീമിനോട് പറയാം.')],
 'തുടക്കത്തിൽ തന്നെ ഡിസൈൻ\nശരിയായി ചെയ്യുക.', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് ഡിസൈൻ ചെയ്യുമ്പോൾ മാറ്റങ്ങൾ വരുത്തേണ്ടി വന്നാൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Things to keep in mind when making changes to your business website design.',
 cap_mg='Business website design cheyyumbol matangal varuthendi vannal shraddikkenda karyangal.')

