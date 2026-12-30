# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd151', 'trader', 'B', 'shop', 'സ്റ്റോക്ക് തീരുമെന്ന് പേടിയാണോ?', [('A', 'wide', 'സുരേഷേ, സ്റ്റോക്ക് തീരുമെന്ന് പേടിയാണോ?'), ('V', 'V', 'ബിനൂ, മുൻകൂട്ടി അറിയാൻ ഡാഷ്ബോർഡിൽ സംവിധാനമുണ്ട്.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?'), ('V', 'wide', 'സ്റ്റോക്ക് കുറയുമ്പോൾ സിസ്റ്റം കാണിച്ചു തരും.'), ('V', 'V', 'ഇത് ബിസിനസ് നഷ്ടങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമായ ഒന്നാണല്ലോ.')],
 'സ്റ്റോക്ക് തീരുന്നത്\nമുൻകൂട്ടി അറിയാം.', topics.CTAS['dash'][0], theme='faq',
 cap_ml='കടയിലെ സ്റ്റോക്ക് തീരുന്നത് മുൻകൂട്ടി അറിയാൻ ഡാഷ്ബോർഡ് എങ്ങനെ സഹായിക്കുന്നു? നിങ്ങളുടെ ബിസിനസിൽ ഇത് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Know beforehand when your stock runs low using a smart dashboard. How do you manage inventory?',
 cap_mg='Stock theerunathu munkootti ariyan dash board eppadi sahayamakkum? Ningal eppadi stock manage cheyyum?')
