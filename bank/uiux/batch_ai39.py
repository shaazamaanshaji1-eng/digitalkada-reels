# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd191', 'nri_business', 'B', 'gulfoffice', 'എന്തുകൊണ്ട് ഡിസൈൻ ടൈംലൈൻ മാറുന്നു?', [('A', 'wide', 'ആസിഫേ, എന്തുകൊണ്ട് ഡിസൈൻ ടൈംലൈൻ മാറുന്നു?'), ('V', 'V', 'ഷഹാനേ, പ്രോജക്റ്റ് ഘടന അനുസരിച്ച് മാറും.'), ('V', 'V', 'പേജുകളുടെ എണ്ണം പ്രധാനമാണ്.'), ('A', 'wide', 'ഇത് എല്ലാവർക്കും ഒരേ പോലെയാണോ?'), ('V', 'V', 'അല്ല, ആവശ്യങ്ങൾ വ്യത്യാസപ്പെടും.'), ('A', 'wide', 'വിശദമായി ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ടൈംലൈൻ മാറും\nചോദ്യം ചെയ്യുക', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഡിസൈൻ ടൈംലൈൻ എന്തുകൊണ്ട് മാറുന്നു എന്ന് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Why design timelines vary based on project needs.',
 cap_mg='Design timeline marunnathu enthukondannu chodhichu manassilaakku.')
