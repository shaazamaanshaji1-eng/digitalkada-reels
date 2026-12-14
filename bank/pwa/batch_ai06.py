# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd028', 'small_shop', 'B', 'teashop', 'ഒരു കോഡ് മതി എല്ലാ ഡിവൈസിലും കിട്ടാൻ?', [('A', 'wide', 'വിഷ്ണൂ, വെവ്വേറെ ആപ്പുകൾ ഉണ്ടാക്കേണ്ടതില്ല.'), ('V', 'V', 'അനൂ, ഒരു വെബ്സൈറ്റ് എല്ലാത്തിനും മതി.'), ('A', 'A', 'എല്ലാ ഫോണിലും കമ്പ്യൂട്ടറിലും വർക്ക് ചെയ്യും.'), ('V', 'wide', 'മെയിന്റനൻസ് വളരെ എളുപ്പമാണ്.')],
 'സമയം ലാഭിക്കാൻ സഹായിക്കുന്ന\nഒരു ഒറ്റ വഴി', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഒരു കോഡ് കൊണ്ട് എല്ലാത്തിലും വർക്ക് ചെയ്യുമോ? ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യം. ഈ വീഡിയോ ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Will one code work on everything? Something online business owners should know. Send this video to a friend.',
 cap_mg='Oru code kondu ellathilum work cheyyumo? Online business cheyyunnavar arinjirikkenda karyam. Ee video oru suhruthinu ayachu kodukku.')

