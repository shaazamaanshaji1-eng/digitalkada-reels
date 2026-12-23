# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd196', 'nri_business', 'A', 'gulfoffice', 'ഡിസൈൻ ചെലവ് എങ്ങനെ തീരുമാനിക്കുന്നു?', [('A', 'wide', 'ആസിഫേ, ഡിസൈൻ ചെലവ് എങ്ങനെ തീരുമാനിക്കുന്നു?'), ('V', 'V', 'ഷഹാനേ, സ്ക്രീനുകളുടെ എണ്ണവും ഫീച്ചറുകളും നോക്കിയാണ്.'), ('V', 'V', 'ഓരോ പ്രൊജക്റ്റും വ്യത്യസ്തമാണ്.'), ('A', 'wide', 'സ്ഥിരമായ തുക ഉണ്ടാകില്ലേ?'), ('V', 'V', 'ഇല്ല, ആവശ്യങ്ങൾക്ക് അനുസരിച്ച് മാറും.'), ('A', 'wide', 'തുടங்கும் മുൻപ് ചോദിച്ചു മനസ്സിലാക്കണം.')],
 'ചെലവ് വ്യത്യാസപ്പെടും\nആവശ്യങ്ങൾ ചോദിച്ചറിയുക', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ ചെലവ് തീരുമാനിക്കുന്നത് എന്തൊക്കെയാണ്? പ്രൊജക്റ്റിന് അനുസരിച്ച് ഇത് മാറും. അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='What determines the cost when designing a business app or website? This varies by project. Comment your thoughts.',
 cap_mg='Business website allengil app design cheyyumbol selavu തീരുമാനikkunnathu enthokkeyaanu? Projectkku anusrithamayi ithu maarum.')
