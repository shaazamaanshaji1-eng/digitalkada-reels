# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd061', 'small_shop', 'B', 'shop', 'ബ്രൗസറിൽ നിന്ന് ഫോൺ ഹോമിൽ ആക്കാമോ?', [('A', 'wide', 'സുരേഷേ, ബ്രൗസറിൽ നിന്ന് ഫോൺ ഹോമിൽ ആക്കാമോ?'), ('V', 'V', 'ബിനൂ, അതെ, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അത് ആപ്പ് പോലെ വർക്ക് ചെയ്യുമോ?'), ('V', 'wide', 'ആപ്പ് പോലെ തന്നെ ഓപ്പൺ ചെയ്യാൻ പറ്റും.'), ('V', 'V', 'പ്ലേ സ്റ്റോർ അപ്രൂവൽ ആവശ്യമില്ലാത്ത സാങ്കേതികവിദ്യയാണിത്.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നോക്കാം.')],
 'ബ്രൗസർ വഴി\nഎളുപ്പത്തിൽ ഇൻസ്റ്റാൾ ചെയ്യാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ബ്രൗസറിൽ നിന്ന് ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാൻ പറ്റുമോ? അറിയാം.',
 cap_en="Can you install a website like an app from browser? Let's check.",
 cap_mg='Browser-il ninnu app pole install cheyyan pattumo? Ariyam.')
