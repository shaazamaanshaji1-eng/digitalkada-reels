# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd084', 'owner_abroad', 'B', 'shop', 'നാട്ടിലെ കടയിലെ വിൽപ്പന ഫോണിൽ കാണാമോ?', [('A', 'wide', 'സുരേഷേ, നാട്ടിലെ കടയിലെ വിൽപ്പന ഫോണിൽ കാണാമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ഡാഷ്ബോർഡ് വഴി തത്സമയം കാണാം.'), ('A', 'A', 'ഇതിന് പ്രത്യേക ആപ്പ് വേണോ?'), ('V', 'wide', 'ഇല്ല, ഫോണിലെ ബ്രൗസർ വഴിയോ ആപ്പ് വഴിയോ നോക്കാം.'), ('V', 'V', 'വരുമാനവും ചെലവുകളും ഇതിൽ കൃത്യമായി കാണിക്കും.'), ('A', 'wide', 'ഞാൻ ഗൾഫിൽ ഇരുന്ന് തന്നെ ഇത് നോക്കട്ടെ.')],
 'നാട്ടിലെ വിൽപ്പന അറിയാം\nഈ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നാട്ടിലെ കടയിലെ വിൽപ്പന ഫോണിൽ കാണാമോ? ഗൾഫിൽ ബിസിനസ് നടത്തുന്ന ഈ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you see home shop sales on your phone? Send this to a friend running a business in the Gulf.',
 cap_mg='Naattile kadayile vilpana phone-il kaanamo? Gulf-il business nadathunna ee suhruthinu ithu ayachu kodukkoo.')

