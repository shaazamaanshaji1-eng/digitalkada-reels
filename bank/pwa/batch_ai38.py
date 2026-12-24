# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd159', 'small_shop', 'A', 'shop', 'പ്ലേ സ്റ്റോർ ഒഴിവാക്കി\nആപ്പ് ഉണ്ടാക്കാമോ?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർമാർക്ക് ഡൗൺലോഡ് ചെയ്യാൻ പ്ലേ സ്റ്റോറിൽ ലിങ്ക് ഇടണമെന്നുണ്ടോ?'), ('V', 'V', 'ബിനൂ, വേണ്ട, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് സ്ക്രീനിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അതെങ്ങനെ സാധിക്കും?'), ('V', 'wide', 'പിഡബ്ല്യുഎ സാങ്കേതികവിദ്യ വെബ്സൈറ്റിൽ ചേർത്താൽ ബ്രൗസർ വഴി ഫോണിൽ സേവ് ചെയ്യാം.'), ('V', 'V', 'പ്ലേ സ്റ്റോർ പരിശോധനയോ കാത്തിരിപ്പോ ഇതിന് ആവശ്യമില്ല.'), ('A', 'wide', 'എന്നാൽ പുതിയ കടയ്ക്ക് ഇത് വളരെ എളുപ്പമാണല്ലോ.')],
 'ബ്രൗസർ വഴി സേവ് ചെയ്യാം\nസ്റ്റോർ അപ്രൂവൽ വേണ്ടാ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോർ സഹായമില്ലാതെ വെബ്സൈറ്റ് ഫോൺ സ്ക്രീനിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാൻ പിഡബ്ല്യുഎ സഹായിക്കും. കസ്റ്റമർമാർക്ക് ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഫോണിൽ ചേർക്കാം. നിങ്ങളുടെ ബിസിനസിന് ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='Learn how Progressive Web Apps allow users to install your website directly to their home screen without using app stores. Streamline customer access effortlessly. Is your business ready for a PWA?',
 cap_mg='Play store illathe website phone screen-ilekk install cheyyaan PWA sahayeekkum. Browser-il ninnu nerittu phone-il sekharikkaam. Ningalude business-nu ith aavashyamundo?')

duo('pwd160', 'restaurant', 'A', 'cafe', 'ഇന്റർനെറ്റ് ഇല്ലാതെ\nവെബ്സൈറ്റ് തുറക്കുമോ?', [('A', 'wide', 'റോഷാ, റെസ്റ്റോറന്റിൽ നെറ്റ് പോയാൽ ഡിജിറ്റൽ മെനു കാണാൻ പറ്റില്ലേ?'), ('V', 'V', 'ആൽവിനേ, പിഡബ്ല്യുഎ ആയിട്ടാണ് ചെയ്തതെങ്കിൽ മുൻപ് കണ്ട വിവരങ്ങൾ കാണാം.'), ('A', 'A', 'നെറ്റ് ഇല്ലാതെയും പ്രവർത്തിക്കുമോ?'), ('V', 'wide', 'പ്രധാന പേജുകൾ ഫോൺ മെമ്മറിയിൽ സേവ് ചെയ്തു വെക്കാൻ ഇതിന് കഴിയും.'), ('V', 'V', 'പക്ഷേ ലൈവ് സ്റ്റോക്ക് വിവരങ്ങൾ അറിയാൻ ഇന്റർനെറ്റ് കണക്ഷൻ വേണം.'), ('A', 'wide', 'എന്നാൽ ഓർഡർ എടുക്കുന്നത് തടസ്സപ്പെടില്ലല്ലോ.')],
 'ഓഫ്\u200cലൈനിലും കാണാം വിവരങ്ങൾ\nകണക്ഷൻ ഇല്ലാതെ തടസ്സമില്ല', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഇന്റർനെറ്റ് റേഞ്ച് കുറവുള്ള സ്ഥലങ്ങളിലും പ്രധാന വെബ് പേജുകൾ കാണിക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കുന്നു. കടകളിലും റെസ്റ്റോറന്റുകളിലും ഇത് വളരെ ഉപകാരപ്രദമാണ്. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Keep essential web pages accessible even when offline using PWA caching capabilities. Great for restaurants and shops facing network drops. Want to explore PWA features?',
 cap_mg='Internet range kuravulla sthalangalilum pradhaana web pagukal kaanikkaan PWA sahayeekkum. Kadakalilum restaurant-ukalilum ithupakaaram cheyyum. Kooduthal ariyaan aagrahamundo?')

duo('pwd161', 'service_business', 'A', 'teashop', 'ഒരു വെബ്സൈറ്റ് ഫോണിലും\nകമ്പ്യൂട്ടറിലും നടക്കുമോ?', [('A', 'wide', 'വിഷ്ണൂ, ലാപ്\u200cടോപ്പിനും ഫോണിനും വേറെ വേറെ വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'അനൂ, വേണ്ട, ഒരു പിഡബ്ല്യുഎ നിർമ്മിച്ചാൽ എല്ലാത്തിലും ഒരുപോലെ പ്രവർത്തിക്കും.'), ('A', 'A', 'സ്ക്രീൻ സൈസ് മാറുമ്പോൾ പ്രശ്നം വരില്ലേ?'), ('V', 'wide', 'ഡിസൈൻ എല്ലാ സ്ക്രീനിലേക്കും തനിയെ അനുയോജ്യമായി മാറും.'), ('V', 'V', 'വിവിധ ഫോണുകൾക്കായി മാറ്റങ്ങൾ പ്രത്യേകം വരുത്തേണ്ടി വരുന്നില്ല.'), ('A', 'wide', 'സമയം ഒരുപാട് ലാഭിക്കാൻ പറ്റുന്ന വഴിയാണല്ലോ.')],
 'എല്ലാ ഫോണിനും ഒരൊറ്റ കോഡ്\nഏത് സ്ക്രീനിലും കൃത്യം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഏത് തരത്തിലുള്ള ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരേപോലെ പ്രവർത്തിക്കുന്ന വെബ്സൈറ്റുകൾ ഉണ്ടാക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. വിവിധ ഡിവൈസുകൾക്കായി വെവ്വേറെ നിർമ്മിക്കേണ്ടതില്ല. നിങ്ങളുടെ വെബ്സൈറ്റ് അനുയോജ്യമാണോ?',
 cap_en='Build once and render properly across desktops and smartphones using Progressive Web Apps. No need for separate device codebases. Is your website fully responsive?',
 cap_mg='Eth tharathilulla phone-ilum computer-ilum orapole pravarthikkunna website-ukal undakkaan PWA sahayeekkum. Vividha devices-naayi vevvere undakkenda. Ningalude website anuyojyamaano?')

duo('pwd162', 'small_shop', 'A', 'home', 'കസ്റ്റമർക്ക് പ്ലേസ്റ്റോർ\nഇൻസ്റ്റാൾ ബോറടിച്ചാൽ?', [('A', 'wide', 'അരുണേ, ആപ്പ് സ്റ്റോറിൽ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്യാൻ ആൾക്കാർക്ക് മടിയാണ്.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ ലിങ്ക് തുറന്ന് ഒറ്റ ക്ലിക്കിൽ സ്ക്രീനിലേക്ക് ചേർക്കാമല്ലോ.'), ('A', 'A', 'മെമ്മറി ഒരുപാട് എടുക്കുമോ ഫോണിൽ?'), ('V', 'wide', 'വളരെ കുറഞ്ഞ സ്റ്റോറേജ് മാത്രമേ ഈ സംവിധാനത്തിന് ആവശ്യമുള്ളൂ.'), ('V', 'V', 'ഡൗൺലോഡ് ചെയ്യാനുള്ള സമയം ലാഭിക്കാൻ ഇതിലൂടെ സാധിക്കും.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന അനിയന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന്\nഈ വിവരം അയച്ചു കൊടുക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='വലിയ ആപ്പുകൾ ഡൗൺലോഡ് ചെയ്യാൻ മടിക്കുന്ന കസ്റ്റമർമാർക്ക് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പിഡബ്ല്യുഎ മികച്ച വഴിയാണ്. കുറഞ്ഞ സ്റ്റോറേജിൽ കൂടുതൽ സവിശേഷതകൾ ലഭിക്കും. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='PWAs require minimal storage and eliminate friction for users hesitant to download large store apps. Share this video with a friend starting a new business.',
 cap_mg='Valiya app-ukal download cheyyaan madikkunna customers-nu eluppathil upayogikkaan PWA mikacha vazhiyaanu. Kuranja storage-il kooduthal saviseshathakal labhikkum. Puthiya business thudangunna koottukaaranu ee video share cheyyu.')
