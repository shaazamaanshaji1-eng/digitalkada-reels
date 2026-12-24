# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd238', 'shop_owner', 'A', 'shop', 'Instagram automation നിയമപരമായോ?\nഅക്കൗണ്ട് പൂട്ടുമോ?', [('A', 'wide', 'സുരേഷേ, ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നത് നിയമപരമാണോ?'), ('V', 'V', 'ബിനൂ, ഔദ്യോഗിക എപിഐ വഴിയാണെങ്കിൽ കുഴപ്പമില്ല.'), ('A', 'A', 'ഫേക്ക് ബോട്ടുകൾ ഉപയോഗിച്ചാലോ?'), ('V', 'wide', 'അക്കൗണ്ട് പൂട്ടാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'മെറ്റയുടെ നിയമങ്ങൾ പാലിക്കേണ്ടതാണ്.'), ('A', 'wide', 'ഇതുശരിയാണോ എന്ന് നോക്കണം.')],
 'ഔദ്യോഗിക മാർഗ്ഗം മാത്രം\nഉപയോഗിക്കുക.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷൻ നിയമപരമാണോ എന്ന് പലരും ചോദിക്കാറുണ്ട്. ഔദ്യോഗിക എപിഐ വഴിയുള്ള ഉപയോഗം പൂർണ്ണമായും സുരക്ഷിതമാണ്. ഫേക്ക് ടൂളുകൾ അക്കൗണ്ടിന് പ്രശ്നം ഉണ്ടാക്കാം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Is Instagram automation legal for your business? Using official APIs is safe, while unofficial bots can harm your account. Always stick to authorized tools.',
 cap_mg='Instagram automation legal ano? Official API use cheyyunnathaanu nallathu. Fake bots account risk cheyyum.')
