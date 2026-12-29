# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd296', 'nri_seller', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് ഓൺലൈൻ കട എങ്ങനെ നോക്കും?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ബിസിനസ്സ് ഗൾഫിലിരുന്ന് ഓൺലൈനായി എങ്ങനെ മാനേജ് ചെയ്യും?'), ('V', 'V', 'ഷഹാനേ, ദിവസവും ഓർഡറുകളും സ്റ്റോക്കും നോക്കാൻ ആളുണ്ടോ എന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'സിസ്റ്റം മാത്രം പോരേ?'), ('V', 'wide', 'പോരാ, ഓർഡർ പാക്ക് ചെയ്യാനും അയക്കാനും ഒരാൾ നാട്ടിൽ വേണം.'), ('V', 'V', 'ഓർഡർ വരുന്ന സമയത്ത് കൃത്യമായ നോട്ടിഫിക്കേഷൻ ഫോണിൽ ലഭിക്കും.'), ('A', 'wide', 'എന്നാൽ നാട്ടിലെ ടീമുമായി സംസാരിച്ച് പ്ലാൻ ചെയ്യാം.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nവിജയകരമായ ബിസിനസ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ഓൺലൈൻ ഷോപ്പ് നിയന്ത്രിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ദിവസേനയുള്ള ഓർഡറുകൾ നോക്കാൻ വ്യക്തമായ ആസൂത്രണം വേണം. ഓൺലൈൻ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസി സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Managing a shop in Kerala from the Gulf requires daily order monitoring and stock management plans. Send this to a friend in the Gulf starting a shop.',
 cap_mg='Gulf-il irunnu naattile online shop engane nokkam? Gulf-il ulla swanthakkarkk ithu ayachu kodukku.')
