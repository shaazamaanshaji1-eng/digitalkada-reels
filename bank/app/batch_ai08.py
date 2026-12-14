# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd047', 'startup_founder', 'B', 'office', 'ആപ്പ് ഉണ്ടാക്കാൻ എത്ര ചെലവ് വരും?', [('A', 'wide', 'രാഹുലേ, എല്ലാവരും ചോദിക്കുന്ന ഒരു പ്രധാന ചോദ്യമാണിത്.'), ('V', 'V', 'നേഹേ, ഫീച്ചറുകളുടെ എണ്ണവും സമയവും അനുസരിച്ച് ഇത് മാറും.'), ('A', 'A', 'ഓരോ പ്രൊജക്റ്റും വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'കൃത്യമായ കണക്ക് ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'നിങ്ങളുടെ ആവശ്യങ്ങൾ\nചെലവ് തീരുമാനിക്കും', topics.CTAS['app'][0], theme='crm',
 cap_ml='ആപ്പ് ഉണ്ടാക്കാൻ എത്ര ചെലവ് വരും? ഇത് പല ഘടകങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു. പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='How much does it cost to build an app? This depends on many factors. Send this video to your friend starting a new business.',
 cap_mg='App undakkan ethra chelavu varum? Itu pala ghatakangalude asrayichirikkunu. Puthiyayi business thudanguna ningalude suhruthinu ee video ayachu kodukku.')

