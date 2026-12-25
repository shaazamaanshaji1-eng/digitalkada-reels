# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd119', 'trader', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്\nകൺട്രോൾ ചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ഷോപ്പിലെ കാര്യങ്ങൾ ഇവിടെയിരുന്ന് എനിക്ക് ലൈവ് ആയി കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, പറ്റും, ഒരു ക്ലൗഡ് ബേസ്ഡ് സോഫ്റ്റ്വെയർ ഉണ്ടെങ്കിൽ എല്ലാം എളുപ്പമാണ്.'), ('A', 'A', 'ഫോണിലൂടെ കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, സെയിൽസ് റിപ്പോർട്ടും സ്റ്റോക്കും ലോകത്ത് എവിടെയിരുന്നും നോക്കാം.'), ('V', 'V', 'ഇത് ബിസിനസ്സിൽ കൂടുതൽ സുതാര്യത കൊണ്ടുവരാൻ സഹായിക്കും.'), ('A', 'wide', 'ഇത് ഗൾഫിലുള്ള പലർക്കും ഉപകാരപ്പെടുന്ന കാര്യമാണ്.')],
 'ഈ വീഡിയോ നാട്ടിൽ ഷോപ്പുള്ള\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സ് നിയന്ത്രിക്കാൻ ആഗ്രഹമുണ്ടോ? ക്ലൗഡ് സോഫ്റ്റ്വെയറുകൾ ഇതിന് നിങ്ങളെ സഹായിക്കും. ഈ വീഡിയോ നാട്ടിൽ ബിസിനസ്സ് ഉള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Manage your Kerala business from the Gulf. Cloud software makes it possible. Send this video to someone starting a shop.',
 cap_mg='Gulf-ilirunnu naattile business control cheyyam. Cloud software upayogichaal ellam simple aanu. Ee video friends-inu ayachu kodukku.')
