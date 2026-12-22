# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd142', 'institute', 'B', 'classroom', 'എല്ലാ ഫോണിനും\nവേറെ വേറെ ആപ്പ് വേണോ?', [('A', 'wide', 'ആദർശേ, നമ്മുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ആൻഡ്രോയിഡിനും ഐഫോണിനും പ്രത്യേകം ആപ്പ് ചെയ്യണോ?'), ('V', 'V', 'നിമ്മീ, വേണ്ട, ഒരു പിഡബ്ല്യുഎ ചെയ്താൽ എല്ലാ ഡിവൈസിലും അത് വർക്ക് ചെയ്യും.'), ('A', 'A', 'കമ്പ്യൂട്ടറിലും ഇത് ആപ്പ് പോലെ ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ലാപ്ടോപ്പിലും ഡെസ്ക്ടോപ്പിലും ഇത് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ അനുസരിച്ചാണ് ഇതിന്റെ നിർമ്മാണ രീതി മാറുന്നത്.'), ('A', 'wide', 'അപ്പോൾ ഒരു തവണ ചെയ്താൽ എല്ലായിടത്തും കിട്ടുമല്ലോ.')],
 'ഒരു തവണ ചെയ്താൽ\nഎല്ലായിടത്തും ലഭ്യം', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഓരോ ഡിവൈസിനും വെവ്വേറെ ആപ്പുകൾ നിർമ്മിക്കുന്നതിന് പകരം പിഡബ്ല്യുഎ പരീക്ഷിക്കൂ. ഇത് ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരേപോലെ പ്രവർത്തിക്കുന്ന സാങ്കേതികവിദ്യയാണ്.',
 cap_en='Stop building separate apps for every platform. Discover how a single PWA build works seamlessly across Android, iPhone, and desktop computers.',
 cap_mg='Oro device-num vevvere app-ukal nirmikkunnathinu pakaram PWA pareekshikku. Ithu phonilum computer-ilum orepole pravarthikkunna sankethikavidyayaanu.')
