# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd262', 'small_shop', 'A', 'shop', 'PWA എന്നാൽ എന്താന്നറിയാമോ?', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റും ആപ്പും തമ്മിൽ എന്താണ് വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, വെബ്സൈറ്റിനെ ആപ്പ് പോലെ ഫോണിൽ വെക്കാൻ പറ്റും.'), ('A', 'A', 'അതായത് പ്ലേ സ്റ്റോറിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യേണ്ടി വരില്ലേ?'), ('V', 'wide', 'ഇല്ല, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് സ്ക്രീനിൽ ആഡ് ചെയ്യാം.'), ('V', 'V', 'ഇതിന് പ്രത്യേക പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഒന്നും വേണ്ട.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ എന്റെ കടയുടെ സൈറ്റിൽ നോക്കട്ടെ.')],
 'ആപ്പ് പോലെ സൈറ്റ്\nഫോണിൽ കിട്ടും', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റിനെ എങ്ങനെ ഫോണിൽ ആപ്പ് പോലെ വെക്കാമെന്ന് നോക്കാം. പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ ഇത് ചെയ്യാൻ പറ്റും. നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റിനായി ഇത് പരീക്ഷിച്ചു നോക്കൂ.',
 cap_en='Learn how to make your website work like a mobile app. You can install it directly without app store approvals. Try this for your business website today.',
 cap_mg='Website-ne engane app pole phone-il vekkamenju nokkaam. Play store approval illathe ithu cheyyan pattum.')
