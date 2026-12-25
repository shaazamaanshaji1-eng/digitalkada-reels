# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd121', 'owner_abroad', 'A', 'home', 'ഗൾഫിലിരുന്ന് ബിസിനസ് കണക്കുകൾ കാണാമോ?', [('A', 'wide', 'അരുണേ, ഗൾഫിലിരുന്ന് ബിസിനസ് കണക്കുകൾ കാണാമോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ഡാഷ്ബോർഡ് ഉപയോഗിച്ച് കാണാം.'), ('A', 'A', 'ഇത് ആർക്കെങ്കിലും അയച്ചു കൊടുക്കാമോ?'), ('V', 'wide', 'നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.'), ('V', 'V', 'എല്ലാവർക്കും എളുപ്പത്തിൽ ഉപയോഗിക്കാം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ അയക്കാം.')],
 'ഈ വിവരം\nസുഹൃത്തിന് അയക്കൂ.', topics.CTAS['dash'][0], theme='new',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് കണക്കുകൾ കാണാം. നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check business sales from abroad. Send this to your friend starting a shop back home.',
 cap_mg='Gulf-il irunnu business kanakkukal kaanaamo? Naattil shop thudangunna suhruthinu ithu ayachu kodukku.')

