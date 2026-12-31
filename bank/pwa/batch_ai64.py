# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd264', 'startup', 'B', 'teashop', 'PWA എന്നാൽ എന്താണ്? ആപ്പും വ്യത്യാസം', [('A', 'wide', 'വിഷ്ണൂ, PWA എന്നാൽ എന്താണ്? ആപ്പും തമ്മിലുള്ള വ്യത്യാസം?'), ('V', 'V', 'അനൂ, ഇതൊരു വെബ്സൈറ്റ് ആണ്, പക്ഷെ ആപ്പ് പോലെ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'രണ്ടും തമ്മിൽ പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ആപ്പിന് പ്ലേ സ്റ്റോർ അപ്രൂവൽ വേണം, ഇതിന് അതിന്റെ ആവശ്യമില്ല.'), ('V', 'V', 'ഒരു കോഡ് മതി ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരുപോലെ പ്രവർത്തിക്കാൻ.'), ('A', 'wide', 'ഇത് സ്റ്റാർട്ടപ്പുകൾക്ക് വലിയ ലാഭമാണല്ലോ.')],
 'പ്ലേ സ്റ്റോർ വേണ്ടാ\nഒരൊറ്റ കോഡ് മതി', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റും ആപ്പും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? പിഡബ്ല്യുഎ എന്നാൽ പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ ആപ്പ് പോലെ പ്രവർത്തിക്കുന്ന വെബ്സൈറ്റ് ആണ്. നിങ്ങൾ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='What is the difference between a website and an app? PWA is a website that works like an app without Play Store approval. Have you tried this?',
 cap_mg='Website-um app-um thammilulla vyathyasam enthaanu? PWA ennaal Play Store approval illaathe app pole pravarthikkunna website aanu. Ningal ithu pareekshichittundo?')
