# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd085', 'delivery_business', 'B', 'office', 'കസ്റ്റമേഴ്സ് നമ്മുടെ ആപ്പ്\nഇൻസ്റ്റാൾ ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ഡെലിവറി ബിസിനസ് തുടങ്ങുമ്പോൾ ആപ്പ് ചെയ്താൽ കസ്റ്റമേഴ്സ് അത് ഫോണിൽ വെക്കുമോ?'), ('V', 'V', 'നേഹേ, എപ്പോഴും ഉപയോഗിക്കുന്ന സർവീസ് ആണെങ്കിൽ അവർ തീർച്ചയായും ഇൻസ്റ്റാൾ ചെയ്യും.'), ('A', 'A', 'പക്ഷേ എല്ലാവരും ആപ്പ് ഡൗൺലോഡ് ചെയ്യാൻ മടിക്കില്ലേ?'), ('V', 'wide', 'അവിടെയാണ് പിഡബ്ല്യുഎ അഥവാ പ്രോഗ്രസീവ് വെബ് ആപ്പിന്റെ പ്രസക്തി.'), ('V', 'V', 'ലിങ്ക് വഴി കേറി ആപ്പ് പോലെ തന്നെ ഉപയോഗിക്കാം, ഫോണിൽ സ്റ്റോറേജ് കുറച്ചു മതി.'), ('A', 'wide', 'അപ്പോൾ ഉപയോഗം അനുസരിച്ചാണല്ലേ ആപ്പ് വേണോ വേണ്ടയോ എന്ന് തീരുമാനിക്കേണ്ടത്.')],
 'ആവശ്യം നോക്കി മാത്രം\nആപ്പ് പ്ലാൻ ചെയ്യൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് മൊബൈൽ ആപ്പ് ആവശ്യമുണ്ടോ? കസ്റ്റമേഴ്സ് ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യുമോ എന്ന് പേടിയുണ്ടോ? ഇത് അറിഞ്ഞിരിക്കൂ.',
 cap_en='Do customers really install your business app? Learn about PWA and how to decide if you need a native app for your delivery business.',
 cap_mg='Ningalude businessinu mobile app aavashyamundo? Customers app install cheyyumo ennu pediyundo? Ithu arinjirikkoo.')
