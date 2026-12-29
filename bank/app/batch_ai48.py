# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd223', 'startup_founder', 'B', 'cafe', 'നമ്മുടെ ആപ്പ് കസ്റ്റമർ\nഫോണിൽ ഡൗൺലോഡ് ചെയ്യുമോ?', [('A', 'wide', 'റോഷാ, പുതിയ ബിസിനസിന് ആപ്പ് ഉണ്ടാക്കിയാൽ ആളുകൾ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യുമോ?'), ('V', 'V', 'ആൽവിനേ, ദിവസവും ഉപയോഗിക്കുന്ന ബിസിനസ് ആണെങ്കിൽ മാത്രം ആളുകൾ ഇൻസ്റ്റാൾ ചെയ്യും.'), ('A', 'A', 'ഇടയ്ക്ക് മാത്രം ഉപയോഗിക്കുന്ന കടയാണെങ്കിലോ?'), ('V', 'wide', 'അത്തരം ആവശ്യങ്ങൾക്ക് വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ ആണ് കൂടുതൽ അനുയോജ്യം.'), ('V', 'V', 'കസ്റ്റമർ ഡൗൺലോഡ് ചെയ്യേണ്ടതുണ്ടോ എന്ന് ആദ്യമേ ആലോചിക്കണം.'), ('A', 'wide', 'മനസ്സിലായി, ആവശ്യമറിഞ്ഞ് വേണം ആപ്പ് പ്ലാൻ ചെയ്യാൻ.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='ബിസിനസിന് വെബ്സൈറ്റ് വേണോ അതോ ആപ്പ് വേണോ എന്ന് എങ്ങനെ തീരുമാനിക്കാം? നിങ്ങളുടെ കസ്റ്റമറുടെ ആവശ്യകത അനുസരിച്ച് മാത്രം ആപ്പ് പ്ലാൻ ചെയ്യുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='How to decide between a website and an app for your business? Plan an app only if your customers really need it on their phones daily. Send this to a friend starting a business.',
 cap_mg='Business-inu website venamo app venamo enn engane theerumaanikkam? Ningalude customer-ude aavashyam anusarichu maathram app plan cheyyuka. Puthiya business thudangunna koottukaaranu ee video ayachu kodukkoo.')

duo('apd226', 'clinic', 'A', 'cafe', 'ആപ്പ് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ\nഎന്താണ് സംഭവിക്കുക?', [('A', 'wide', 'റോഷാ, ക്ലിനിക്കിന്റെ ആപ്പ് നിർമ്മിച്ച ശേഷം അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'ആൽവിനേ, ഫോണുകളിൽ പുതിയ വേർഷനുകൾ വരുമ്പോൾ ആപ്പ് പ്രവർത്തിക്കാതെയാകാം.'), ('A', 'A', 'നിരന്തരം മാറ്റങ്ങൾ വരുത്തേണ്ട ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'പുതിയ ഫോൺ വേർഷനുകൾക്ക് അനുയോജ്യമായി ആപ്പ് പുതുക്കി നൽകേണ്ടതുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് കൃത്യമായ മെയിന്റനൻസ് ആപ്പുകൾക്ക് അത്യാവശ്യമാണ്.'), ('A', 'wide', 'ഇനി മുതൽ അപ്ഡേറ്റുകൾ കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'ആപ്പ് അപ്ഡേറ്റ്\nകൃത്യമാക്കൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='മൊബൈൽ ആപ്പുകൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ എന്താണ് സംഭവിക്കുക? പുതിയ ഫോൺ വേർഷനുകളിൽ ആപ്പ് തടസ്സമില്ലാതെ പ്രവർത്തിക്കാൻ കൃത്യമായ അപ്ഡേറ്റുകൾ വേണം. സംശയങ്ങൾക്ക് ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What happens if you do not update your mobile app regularly? Apps need ongoing maintenance to stay compatible with new operating system updates. Comment APP for details.',
 cap_mg='Mobile app-ukal krthyamaayi update cheyyathirunnaal enthanu sambhavikkuka? Puthiya phone version-kalil app thadassamillaathe pravarthikkaan updates venam. Samshayangalude APP enn comment cheyyoo.')

duo('apd227', 'nri_business', 'A', 'gulfoffice', 'ആപ്പ് നിർമ്മിക്കും മുൻപ്\nചോദിക്കേണ്ട ചോദ്യങ്ങൾ', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ ബിസിനസിന് ആപ്പ് ചെയ്യും മുൻപ് എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ഷഹാനേ, ആദ്യം കസ്റ്റമർക്ക് ഇൻസ്റ്റാൾ ചെയ്യേണ്ട ആവശ്യമുണ്ടോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'വെബ്സൈറ്റ് മതിയാകുമോ എന്ന് എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'wide', 'സ്ഥിരം ഉപയോഗമില്ലാത്ത ബിസിനസിന് വെബ്സൈറ്റ് ആയിരിക്കും കൂടുതൽ സൗകര്യം.'), ('V', 'V', 'ഫീച്ചറുകളും സ്ക്രീനുകളുടെ എണ്ണവും അനുസരിച്ചാണ് നിർമ്മാണം പ്ലാൻ ചെയ്യുന്നത്.'), ('A', 'wide', 'ശരിയായ ചോദ്യങ്ങൾ ചോദിച്ച് തീരുമാനം എടുക്കാം.')],
 'ചോദ്യങ്ങൾ ചോദിച്ച്\nതീരുമാനിക്കൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഗൾഫിലെ നിങ്ങളുടെ ബിസിനസിന് പുതിയ മൊബൈൽ ആപ്പ് പ്ലാൻ ചെയ്യുകയാണോ? വെബ്സൈറ്റ് വേണോ ആപ്പ് വേണോ എന്ന് ആദ്യം തന്നെ ചോദിച്ച് മനസ്സിലാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning an app for your NRI business in Kerala or Gulf? Ask the right questions first to see if a mobile app or a website fits your workflow. Comment APP to clear your doubts.',
 cap_mg='Gulf-ile ningalude business-inu puthiya mobile app plan cheyyukayaano? Website venamo app venamo enn aadhyame chodichu manassilaakkoo. Kooduthal ariyan APP enn comment cheyyoo.')

duo('apd228', 'startup_founder', 'B', 'shop', 'ബിസിനസിന് ആപ്പ് വേണോ\nവെബ്സൈറ്റ് മതിയോ?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഓൺലൈൻ ബിസിനസിന് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ?'), ('V', 'V', 'ബിനൂ, കസ്റ്റമറിന് ഫോണിൽ ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യേണ്ട കാര്യമുണ്ടോ എന്ന് നോക്കുക.'), ('A', 'A', 'ഇൻസ്റ്റാൾ ചെയ്യേണ്ട ആവശ്യമില്ലെങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'എങ്കിൽ സാധാരണ വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ ഉപയോഗിക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'ബിസിനസിന്റെ സ്വഭാവം അനുസരിച്ചാണ് ഇത് തിരഞ്ഞെടുക്കേണ്ടത്.'), ('A', 'wide', 'എന്റെ ബിസിനസ് ആവശ്യത്തിന് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കാം.')],
 'ആവശ്യത്തിന് അനുയോജ്യമായത്\nതിരഞ്ഞെടുക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='കേരളത്തിലെ ബിസിനസുകൾക്ക് വെബ്സൈറ്റാണോ ആപ്പാണോ കൂടുതൽ അനുയോജ്യം? കസ്റ്റമർ ഉപയോഗിക്കുന്ന രീതി അനുസരിച്ച് ശരിയായ പ്ലാറ്റ്ഫോം തിരഞ്ഞെടുക്കൂ. കൂടുതൽ അറിവിന് ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Should your business build a custom app or a fast website? Choose based on how frequently your customers need your service. Comment APP for tech tips.',
 cap_mg='Kerala-yile business-ukalkku website aano app aano kooduthal anuyoagyam? Customer upayoagikkunna reethi anusarichu shariyaaya platform thiranjeduppoo. Kooduthal arivinu APP enn comment cheyyoo.')

duo('apd229', 'delivery_business', 'B', 'teashop', 'ആപ്പിൾ സ്റ്റോറിലും പ്ലേ സ്റ്റോറിലും\nആപ്പ് ഇടാൻ', [('A', 'wide', 'വിഷ്ണൂ, ആൻഡ്രോയിഡിലും ഐഫോണിലും ഒരുപോലെ ആപ്പ് എങ്ങനെ നൽകാം?'), ('V', 'V', 'അനൂ, ആൻഡ്രോയിഡിന് ഗൂഗിൾ പ്ലേയിലും ഐഫോണിന് ആപ്പ് സ്റ്റോറിലും അക്കൗണ്ട് വേണം.'), ('A', 'A', 'ഇവ രണ്ടിന്റെയും പ്രൊസസ്സ് ഒരുപോലെയാണോ?'), ('V', 'wide', 'അല്ല, ഗൂഗിൾ പ്ലേക്കും ആപ്പിൾ സ്റ്റോറിനും വ്യത്യസ്ത രജിസ്ട്രേഷനാണ് ഉള്ളത്.'), ('V', 'V', 'രണ്ടു കൂട്ടരും ആപ്പുകൾ പരിശോധിച്ച് അനുമതി നൽകിയ ശേഷമാണ് ലഭ്യമാക്കുക.'), ('A', 'wide', 'പ്ലാറ്റ്ഫോമുകളുടെ പ്രത്യേകതകൾ മനസ്സിലാക്കി മുന്നോട്ട് പോകാം.')],
 'സ്റ്റോറുകളുടെ രീതി\nഅറിഞ്ഞ് ചെയ്യൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='മൊബൈൽ ആപ്പ് ഡെവലപ്മെന്റിൽ ആൻഡ്രോയിഡ്, ഐഫോൺ സ്റ്റോറുകളുടെ വ്യത്യാസങ്ങൾ അറിഞ്ഞിരിക്കാം. ഗൂഗിൾ പ്ലേ, ആപ്പിൾ ആപ്പ് സ്റ്റോർ മാനദണ്ഡങ്ങൾ മനസ്സിലാക്കൂ. സംശയങ്ങൾക്ക് ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn the essential differences between publishing on Google Play and Apple App Store. Both platforms follow distinct guidelines and memberships. Comment APP to learn more.',
 cap_mg='Mobile app development-il Android, iPhone store-ukalude vyathyasangal arinjirikkaam. Google Play, Apple App Store maanadhandangal manassilaakkoo. Samshayangalukku APP enn comment cheyyoo.')

