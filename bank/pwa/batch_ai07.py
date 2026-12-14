# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd029', 'small_shop', 'A', 'shop', 'പിഡബ്ല്യുഎ എന്നാൽ എന്താണിത്?', [('A', 'wide', 'സുരേഷേ, ബ്രൗസറിൽ നിന്ന് ഫോണിലേക്ക് ആപ്പ് പോലെ വെബ്സൈറ്റ് ഇടാം.'), ('V', 'V', 'ബിനൂ, പ്ലേ സ്റ്റോർ ഒന്നും ഇതിനായി ആവശ്യം വരില്ല.'), ('A', 'A', 'ഫോണിൽ ഓഫ്\u200cലൈനായും ഇത് ഭാഗികമായി വർക്ക് ചെയ്യും.'), ('V', 'wide', 'ഒരു കോഡ് മതി എല്ലാ ഡിവൈസിലും കിട്ടാൻ.')],
 'ആപ്പ് പോലെ പ്രവർത്തിക്കുന്ന\nവെബ്സൈറ്റ് സംവിധാനം.', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ബ്രൗസറിൽ നിന്ന് ഫോണിലേക്ക് വെബ്സൈറ്റ് ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാം. പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഒന്നും ഇതിന് ആവശ്യമില്ല. നിങ്ങളുടെ ബിസിനസിന് ഇതിനെക്കുറിച്ച് അറിയാമോ?',
 cap_en='You can install a website like an app directly from the browser. It does not need Play Store approval. Did you know about this?',
 cap_mg='Browser-il ninnu phone-ilekku website app pole install cheyyam. Play Store approval onnum ithinu avashyamyilla. Ningalude business-inithineppari ariyamo?')
