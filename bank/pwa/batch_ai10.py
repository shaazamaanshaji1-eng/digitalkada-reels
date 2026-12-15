# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd038', 'small_shop', 'A', 'shop', 'ആപ്പ് വേണോ പിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'സുരേഷേ, ആപ്പ് വേണോ പിഡബ്ല്യുഎ മതിയോ?'), ('V', 'V', 'ബിനൂ, ബ്രൗസറിൽ നിന്ന് ഫോണിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ പ്ലേ സ്റ്റോർ വേണോ?'), ('V', 'wide', 'അപ്രൂവൽ ആവശ്യമില്ല, ഒരു ബിൽഡ് മതി.'), ('V', 'V', 'ഓഫ്\u200cലൈനിലും വർക്ക് ചെയ്യും നോട്ടിഫിക്കേഷൻ തരാം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നോക്കാം.')],
 'ആപ്പ് പോലെ പ്രവർത്തിക്കും\nഎളുപ്പത്തിൽ ഉപയോഗിക്കാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ബിസിനസിനായി ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ എന്ന് നോക്കാം. പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ എങ്ങനെ ഇൻസ്റ്റാൾ ചെയ്യാം?',
 cap_en='Do you need an app or is a PWA enough for your business? Learn how to install without Play Store.',
 cap_mg='Business-nu app venamo PWA mathiyo? Play Store approval illathe engane install cheyyamennu nokku.')
