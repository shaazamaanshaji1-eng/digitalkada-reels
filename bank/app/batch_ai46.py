# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd217', 'startup_founder', 'A', 'cafe', 'ആപ്പിന്റെ ചെലവ് എങ്ങനെ തീരുമാനിക്കാം?', [('A', 'wide', 'റോഷാ, ആപ്പ് ഉണ്ടാക്കാൻ എത്ര ചെലവ് വരും?'), ('V', 'V', 'ആൽവിനേ, ചെലവ് ഓരോ പ്രൊജക്റ്റിനും മാറും.'), ('A', 'A', 'എന്തൊക്കെയാണ് അതിനെ സ്വാധീനിക്കുന്നത്?'), ('V', 'wide', 'സ്ക്രീനുകളുടെ എണ്ണവും ഫീച്ചറുകളും നോക്കണം.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയും പ്രധാനമാണ്.'), ('A', 'wide', 'ഇതൊക്കെ ചോദിച്ചു മനസ്സിലാക്കണം അല്ലേ?')],
 'ഫീച്ചറുകൾ നോക്കി\nതീരുമാനിക്കുക', topics.CTAS['app'][0], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മാണ ചെലവ് എന്തൊക്കെ കാര്യങ്ങളെ ആശ്രയിച്ചാണ് ഇരിക്കുന്നത്? ഫീച്ചറുകളും സ്ക്രീനുകളും എങ്ങനെ പ്ലാൻ ചെയ്യാം.',
 cap_en='What decides the cost of building a mobile app? Learn about features, screens, and maintenance.',
 cap_mg='App nirmaana chelav enthokke karyangale ashrayichaanu irikkunnathu? Features-um screens-um engane plan cheyyam.')
