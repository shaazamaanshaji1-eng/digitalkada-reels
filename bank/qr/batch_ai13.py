# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd068', 'cafe', 'A', 'cafe', 'കഫേകളിൽ ആപ്പുകൾ ഇല്ലാതെ മെനു കാണാമോ?', [('A', 'wide', 'റോഷാ, കഫേകളിൽ ആപ്പുകൾ ഇല്ലാതെ മെനു കാണാമോ?'), ('V', 'V', 'ആൽവിനേ, തീർച്ചയായും, ക്യൂആർ കോഡ് സ്കാൻ ചെയ്താൽ മതി.'), ('A', 'A', 'അതിന് വേറെ ആപ്പ് ഡൗൺലോഡ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'വേണ്ട, ഫോണിലെ ക്യാമറ വെച്ച് സ്കാൻ ചെയ്താൽ തുറക്കും.'), ('V', 'V', 'ബ്രൗസറിൽ തന്നെ മെനു കൃത്യമായി കാണാൻ സാധിക്കും.'), ('A', 'wide', 'അത് കസ്റ്റമർമാർക്ക് വളരെ എളുപ്പമാണ്.')],
 'ആപ്പുകൾ ഒന്നും ഡൗൺലോഡ് ചെയ്യേണ്ട\nബ്രൗസറിൽ നേരിട്ട് കാണാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='കസ്റ്റമർമാർക്ക് ആപ്പുകൾ ഒന്നും ഇല്ലാതെ ക്യൂആർ കോഡ് വഴി കഫേ മെനു കാണാം. ക്യാമറ വെച്ച് സ്കാൻ ചെയ്താൽ മാത്രം മതി. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Customers can view cafe menus via QR codes without downloading any apps. Share this with your friends.',
 cap_mg='Customers-nu appukal onnum illathe QR code vazhi menu kanam. Share this with your friends.')
