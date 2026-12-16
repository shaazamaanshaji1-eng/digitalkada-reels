# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt111', 'handmade_seller', 'A', 'cafe', '3 കാര്യം: ഓൺലൈൻ ഷോപ്പ് ഫോട്ടോ', [('A', 'wide', 'റോഷാ, ഹാൻഡ്മെയ്ഡ് പ്രോഡക്റ്റുകൾ ഓൺലൈൻ വിൽക്കാൻ ഫോട്ടോ എങ്ങനെ?'), ('V', 'V', 'ആൽവിനേ, ക്ലിയർ, നല്ല ലൈറ്റിംഗുള്ള ഫോട്ടോകൾ എടുക്കണം.'), ('A', 'A', 'എന്തെല്ലാം ഫീച്ചർ വേണം?'), ('V', 'wide', 'പ്രോഡക്റ്റ് ഡെസ്ക്രിപ്ഷൻ, സ്റ്റോക്ക് നമ്പർ, സൈസ് ഓപ്ഷനുകൾ വേണം.'), ('V', 'V', 'മോബൈലിൽ നന്നായി കാണുന്ന രീതിയിൽ ഡിസൈൻ ചെയ്യണം.'), ('A', 'wide', 'എന്റെ ഫോട്ടോകൾ പരിശോധിക്കാം.')],
 'ഫോട്ടോ ശരിയാക്കി\nപിന്നെ വിൽക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഹാൻഡ്മെയ്ഡ് സെയിലർമാർക്ക് നല്ല ഫോട്ടോകൾ അത്യാവശ്യമാണ്. പ്രോഡക്റ്റ് ഡെസ്ക്രിപ്ഷൻ ക്ലയർ ആയിരിക്കണം. നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പ് ഫോട്ടോകൾ ശരിയാണോ?',
 cap_en='Handmade sellers need good photos. Product description must be clear. Are your online shop photos right?',
 cap_mg='Handmade sellers need good photos. Product description must be clear. Are your online shop photos right?')

duo('spd113', 'boutique', 'B', 'hotellobby', 'ഓൺലൈൻ ഷോപ്പ് സ്റ്റോക്ക് നോക്കും?', [('A', 'wide', 'ജെയ്സൺ, ബുട്ടിക്കിന് ഓൺലൈൻ സ്റ്റോക്ക് നോക്കാനു എന്തൊക്കെ വേണം?'), ('V', 'V', 'നീതൂ, സ്റ്റോക്ക് നമ്പർ, സൈസ്, കളർ ഓപ്ഷനുകൾ എന്ട്രി ചെയ്യണം.'), ('A', 'A', 'ഓർഡർ കിട്ടുമ്പോൾ എന്തു ചെയ്യും?'), ('V', 'wide', 'ഓർഡർ നോട്ടിഫിക്കേഷൻ ലഭിക്കും. സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യാം.'), ('V', 'V', 'ആരാണ് ഡൈലി സ്റ്റോക്ക് നോക്കുന്നത് എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'എന്റെ സ്റ്റോക്ക് നോക്കൽ സിസ്റ്റം പരിശോധിക്കാം.')],
 'സ്റ്റോക്ക് നോക്കി\nപിന്നെ വിൽക്കൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ബുട്ടിക്കുകൾക്ക് ഓൺലൈൻ സ്റ്റോക്ക് നോക്കൽ സിസ്റ്റം അത്യാവശ്യമാണ്. ഓർഡർ നോട്ടിഫിക്കേഷൻ ലഭിക്കും. നിങ്ങളുടെ സ്റ്റോക്ക് നോക്കൽ സിസ്റ്റം ക്ലയർ ആണോ?',
 cap_en='Boutiques need an online stock management system. Order notification is received. Is your stock system clear?',
 cap_mg='Boutiques need an online stock management system. Order notification is received. Is your stock system clear?')

