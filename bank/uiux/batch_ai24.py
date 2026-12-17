# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd113', 'nri_business', 'A', 'gulfoffice', 'ഡിസൈൻ ടൈംലൈൻ എന്തുകൊണ്ട് മാറുന്നു?', [('A', 'wide', 'ആസിഫേ, ഡിസൈൻ ടൈംലൈൻ എന്തുകൊണ്ട് നീണ്ടുപോകുന്നു?'), ('V', 'V', 'ഷഹാനേ, ഫീച്ചറുകളുടെ എണ്ണം അനുസരിച്ച് മാറും.'), ('A', 'A', 'അത് എങ്ങനെ മുൻകൂട്ടി അറിയാം?'), ('V', 'wide', 'ആവശ്യമായ സ്ക്രീനുകൾ എത്രയെന്ന് നോക്കണം.'), ('V', 'V', 'ഓരോ പ്രൊജക്റ്റും വ്യത്യസ്തമാണ്.'), ('A', 'wide', 'ഞാൻ ആദ്യം പ്ലാൻ ചെയ്യാം.')],
 'ടൈംലൈൻ വ്യത്യാസപ്പെടാം\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ബിസിനസ് പ്രൊജക്റ്റുകളുടെ ഡിസൈൻ ടൈംലൈൻ മാറുന്നത് എന്തുകൊണ്ട് എന്ന് മനസ്സിലാക്കൂ.',
 cap_en='Why project design timelines change based on features and screens.',
 cap_mg='Business project design timeline marunnathu enthukondennu manassilakkuka.')
