# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd069', 'nri_seller', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിൽ\nഓൺലൈൻ ഷോപ്പ് തുടങ്ങാമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ബിസിനസ് ഇവിടെയിരുന്ന് എങ്ങനെ നിയന്ത്രിക്കാൻ പറ്റും?'), ('V', 'V', 'ഷഹാനേ, സ്റ്റോക്കും ഓർഡറുകളും നോക്കാൻ ഒരു ഓൺലൈൻ സിസ്റ്റം ഉണ്ടെങ്കിൽ എളുപ്പമാണ്.'), ('A', 'A', 'പേയ്മെന്റും നോട്ടിഫിക്കേഷനും ഫോണിൽ തന്നെ ലഭിക്കാൻ സൗകര്യമുണ്ട്.'), ('V', 'wide', 'വിശ്വസ്തരായ ആളുകൾ നാട്ടിൽ ഡെലിവറി നോക്കാൻ ഉണ്ടെങ്കിൽ ഇത് സാധ്യമാണ്.')],
 'ദൂരം ഒരു\nതടസ്സമല്ല ബിസിനസ്സിൽ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സ് നിയന്ത്രിക്കാൻ ഡിജിറ്റൽ സംവിധാനങ്ങൾ സഹായിക്കും. ഓർഡറുകൾ ഫോണിലൂടെ തന്നെ അറിയാം. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Digital systems can help you manage your business back home from the Gulf. Track orders on your phone. Share this video.',
 cap_mg='Gulf-ilirunnu naattile business niyanthrikkan digital samvidhanangal sahayikkum. Orders phone-iloode thanne ariyam. Ee video share cheyyu.')
