# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd181', 'small_shop', 'A', 'shop', 'ആപ്പ് വേണോ പിഡബ്ല്യുഎ മതിയോ ബിസിനസിന്?', [('A', 'wide', 'സുരേഷേ, ചെറിയ കടയ്ക്ക് ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ?'), ('V', 'V', 'ബിനൂ, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഫോണിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം പിഡബ്ല്യുഎ.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രത്യേകത?'), ('V', 'wide', 'ആപ്പ് സ്റ്റോർ അപ്രൂവൽ കാത്തുനിൽക്കേണ്ടി വരില്ല.'), ('V', 'V', 'ഒരു കോഡ് മതി ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരുപോലെ പ്രവർത്തിക്കാൻ.'), ('A', 'wide', 'ഇത് എനിക്ക് പെട്ടെന്ന് നോക്കണം.')],
 'ആപ്പ് പോലെ പ്രവർത്തിക്കും\nഎളുപ്പമാണ് ഉപയോഗിക്കാൻ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ചെറിയ ബിസിനസുകൾക്ക് ആപ്പ് വേണോ പിഡബ്ല്യുഎ മതിയോ എന്ന് നോക്കാം. ഇതിന്റെ പ്രത്യേകതകൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en="Do small businesses need an app or is a PWA enough? Let's check how it works without app stores. Drop your questions below.",
 cap_mg='Cheriya business-ukalkku app veno PWA mathiyo ennu nokkaam. Ithu eppadi work cheyyum ennu ariyamo? Comment cheyyoo.')
