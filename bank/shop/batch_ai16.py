# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd078', 'nri_seller', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിൽ ഷോപ്പ് നോക്കാമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിൽ ഷോപ്പ് നോക്കാമോ?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ വഴി തീർച്ചയായും നോക്കാം.'), ('A', 'A', 'ഓർഡറുകൾ എങ്ങനെ മാനേജ് ചെയ്യും?'), ('V', 'wide', 'സ്റ്റോക്കും ഓർഡറും നോക്കാൻ ആളുകൾ വേണം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും ഓൺലൈനിൽ കാണാം.'), ('A', 'wide', 'ഇത് ദൂരെയിരുന്ന് നോക്കാൻ എളുപ്പമാണ്.')],
 'ദൂരെയിരുന്നും\nബിസിനസ് നിയന്ത്രിക്കാം', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ഓൺലൈൻ ഷോപ്പ് നോക്കാമോ? ഓർഡറുകളും സ്റ്റോക്കും കൃത്യമായി മാനേജ് ചെയ്താൽ എളുപ്പമാണ്.',
 cap_en='Can you run a shop back home while in the Gulf? Yes, with proper online management and a reliable local team.',
 cap_mg='Gulf-il irunnu naattile shop nokkaamo? Orders-um stock-um sariyayi manage cheythal ithu sahajamayi nadathum.')
