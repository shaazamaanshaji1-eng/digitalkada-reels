# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd095', 'small_shop', 'A', 'shop', 'ആപ്പും വെബ്സൈറ്റും തമ്മിലുള്ള\nപ്രധാന വ്യത്യാസം എന്താണ്?', [('A', 'wide', 'സുരേഷേ, ചെറിയ കടയ്ക്ക് ആപ്പും വെബ്സൈറ്റും തമ്മിലുള്ള വ്യത്യാസം എന്താ?'), ('V', 'V', 'ബിനൂ, ബ്രൗസറിൽ തുറക്കുന്നതാണ് വെബ്സൈറ്റ്. ഫോണിൽ ഡൗൺലോഡ് ചെയ്യുന്നത് ആപ്പ്.'), ('A', 'A', 'രണ്ടും കൂടിച്ചേർന്ന വഴി ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, അതാണ് പിഡബ്ല്യുഎ. വെബ്സൈറ്റ് പോലെ തുറക്കാം, ഫോണിലേക്ക് ഇൻസ്റ്റാളും ചെയ്യാം.'), ('V', 'V', 'പ്ലേ സ്റ്റോറിൽ പോകാതെ തന്നെ ഉപഭോക്താക്കൾക്ക് ഹോം സ്ക്രീനിൽ വെക്കാം.'), ('A', 'wide', 'എന്നാൽ കടയ്ക്ക് അത് ചെയ്താൽ മതിയല്ലോ.')],
 'ലളിതമായ വഴി തിരഞ്ഞെടുക്കൂ.\nബിസിനസ് വളർത്തൂ.', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റ് ഒരു ആപ്പ് പോലെ ഉപഭോക്താക്കളുടെ ഫോണിൽ എത്തിക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. പ്ലേ സ്റ്റോറിലെ ചെലവുകൾ ഒഴിവാക്കി ലിങ്ക് വഴി തന്നെ ഇൻസ്റ്റാൾ ചെയ്യാം. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Learn the main difference between a traditional website and a progressive web app for your small business in Kerala. PWA allows direct installation without app stores. Want to know more?',
 cap_mg='Ningale business-nu app venamo website mathiyo? PWA vazhi randum orumichu konduvaram. Kooduthal ariyan PWA ennu comment cheyyu.')

duo('pwd099', 'startup', 'A', 'hotellobby', 'നെറ്റ് പോയാലും\nവെബ്സൈറ്റ് പ്രവർത്തിക്കുമോ?', [('A', 'wide', 'ജെയ്സൺ, ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലാതെ വെബ്സൈറ്റ് പ്രവർത്തിക്കുമോ?'), ('V', 'V', 'നീതൂ, പിഡബ്ല്യുഎ ആണെങ്കിൽ ഓഫ്\u200cലൈനിലും ചില വിവരങ്ങൾ കാണാൻ സാധിക്കും.'), ('A', 'A', 'അതെങ്ങനെ സാധ്യമാകും?'), ('V', 'wide', 'നേരത്തെ കണ്ട പേജുകൾ ഫോൺ മെമ്മറിയിൽ സേവ് ചെയ്തു വെക്കുന്നതുകൊണ്ടാണിത്.'), ('V', 'V', 'റെറ്റ് ഇല്ലെങ്കിലും ആളുകൾക്ക് ബിസിനസ് വിവരങ്ങൾ പരിശോധിക്കാം.'), ('A', 'wide', 'ഇത് സ്റ്റാർട്ടപ്പിന് വലിയ നേട്ടമാണല്ലോ.')],
 'ഓഫ്\u200cലൈനിലും വിവരങ്ങൾ നൽകാം.\nകസ്റ്റമറെ കൂടെ നിർത്താം.', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലാത്ത സമയത്തും വെബ്സൈറ്റ് പേജുകൾ ഉപഭോക്താവിന് ലഭ്യമാക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. നിങ്ങളുടെ പുതിയ ബിസിനസിന് ഇത് എങ്ങനെ ഉപയോഗിക്കാം എന്നറിയണോ?',
 cap_en='Keep your basic business info accessible even when offline using progressive web apps. Perfect for startups building initial user retention. Want to know more?',
 cap_mg='Net illengilum website kaanaam. Offline feature ulla PWA-ye kurichu ariyan PWA ennu comment cheyyu.')
