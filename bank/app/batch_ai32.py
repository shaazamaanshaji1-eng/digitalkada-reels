# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd146', 'delivery_business', 'B', 'shop', 'കസ്റ്റമർ ആപ്പ്\nഡൗൺലോഡ് ചെയ്യുമോ?', [('A', 'wide', 'സുരേഷേ, ഡെലിവറി ബിസിനസിന് പുതിയ ആപ്പ് ഉണ്ടാക്കിയാൽ ആളുകൾ ഫോണിൽ വെച്ചുകൊണ്ടിരിക്കുമോ?'), ('V', 'V', 'ബിനൂ, ദിവസവും ഉപയോഗിക്കുന്ന സേവനമാണെങ്കിൽ ആളുകൾ ആപ്പ് ഫോണിൽ സൂക്ഷിക്കും.'), ('A', 'A', 'ഇടയ്ക്കിടെ മാത്രം വരുന്നവരോ?'), ('V', 'wide', 'അങ്ങനെയുള്ളവർക്ക് ആപ്പിന് പകരം പിഡബ്ല്യുഎ വെബ്\u200cസൈറ്റ് നൽകുന്നതാണ് നല്ലത്.'), ('V', 'V', 'കസ്റ്റമറുടെ ആവശ്യാനുസരണം വേണം ആപ്പ് നിർമ്മിക്കാൻ.'), ('A', 'wide', 'മനസ്സിലായി, ആവശ്യമനുസരിച്ച് പ്ലാൻ ചെയ്യാം.')],
 'ഉപയോഗം അനുസരിച്ച് മാത്രം\nആപ്പുകൾ പ്ലാൻ ചെയ്യൂ.', topics.CTAS['app'][0], theme='crm',
 cap_ml='കസ്റ്റമേഴ്സ് നിങ്ങളുടെ ബിസിനസ് ആപ്പ് ഫോണിൽ സൂക്ഷിക്കുമോ? ദിവസവും ആവശ്യമുള്ള സേവനങ്ങൾക്കാണോ ആപ്പ് നൽകേണ്ടത് എന്ന് ചിന്തിക്കൂ. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Will customers keep your app installed? Consider if your service is used daily or if a web solution is better. Watch for details.',
 cap_mg='Customers ningalude business app phonil sookshikkumo? Divasavum aavashyamulla sevanangalkkaano app nalkendath enn chinthikkoo. Kooduthal ariyan comment cheyyoo.')

duo('apd147', 'nri_business', 'B', 'gulfoffice', 'പ്ലേ സ്റ്റോറിൽ\nആപ്പ് എത്തിക്കാൻ', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ ബിസിനസിന് പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഇടാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഷഹാനേ, ഗൂഗിൾ പ്ലേയിൽ വൺ-ടൈം ഡെവലപ്പർ രജിസ്ട്രേഷൻ ആവശ്യമാണ്.'), ('A', 'A', 'ഐഫോൺ ആപ്പിന് ഇതിലും വ്യത്യാസമുണ്ടോ?'), ('V', 'wide', 'ഐഫോൺ ആപ്പിന് ആപ്പിൾ ഡെവലപ്പർ മെമ്പർഷിപ്പ് വർഷം തോറും വേണം.'), ('V', 'V', 'രണ്ടിലും ആപ്പുകൾ പരിശോധിച്ച ശേഷമേ പബ്ലിഷ് ചെയ്യൂ.'), ('A', 'wide', 'ഇത് ഗൾഫിൽ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ഗൾഫിൽ ബിസിനസ് ഉള്ള\nകൂട്ടുകാർക്ക് ഇത് അയക്കൂ.', topics.CTAS['app'][0], theme='new',
 cap_ml='ആൻഡ്രോയിഡ്, ഐഫോൺ ആപ്പുകൾ പബ്ലിഷ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയാമോ? സ്റ്റോർ രജിസ്ട്രേഷൻ രീതികൾ വ്യത്യസ്തമാണ്. ഗൾഫിൽ ബിസിനസ് ഉള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know what is required to publish apps on Play Store and App Store? Store registrations differ for both. Send this to a friend in Gulf.',
 cap_mg='Android, iPhone app-ukal publish cheyyumbol shraddhikkenda karyangal ariyaamo? Store registration reethikal vyathyasthamaanu. Gulf-il business ulla suhruthin ith ayachu kodukkoo.')

duo('apd149', 'institute', 'A', 'classroom', 'ആപ്പ് തുടങ്ങും മുൻപ്\nചോദിക്കേണ്ടത്', [('A', 'wide', 'ആദർശേ, ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ആപ്പ് ചെയ്യും മുൻപ് ഡെവലപ്പറോഡ് എന്ത് ചോദിക്കണം?'), ('V', 'V', 'നിമ്മീ, ആവശ്യമായ ഫീച്ചറുകളും പേജുകളുടെ എണ്ണവും ആദ്യം ചർച്ച ചെയ്യണം.'), ('A', 'A', 'ഹോസ്റ്റിംഗും മെയിന്റനൻസും കൂടെ ചോദിക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ പ്രോജക്റ്റിനും ഇവ വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'തുടർന്ന് വേണ്ട മാറ്റങ്ങളെക്കുറിച്ച് വ്യക്തത വരുത്തണം.'), ('A', 'wide', 'ഇനി കൃത്യമായി കാര്യങ്ങൾ ചോദിച്ച് മനസ്സിലാക്കാം.')],
 'ആവശ്യങ്ങൾ വ്യക്തമാക്കി മാത്രം\nആപ്പ് നിർമ്മാണം തുടങ്ങൂ.', topics.CTAS['app'][0], theme='crm',
 cap_ml='ബിസിനസ് ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് എന്തൊക്കെ ചോദിക്കണമെന്ന് അറിയാമോ? ഫീച്ചറുകളും മെയിന്റനൻസും മുൻകൂട്ടി ചർച്ച ചെയ്യുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know what to ask before starting an app project? Discuss features and ongoing maintenance early. Comment to learn more.',
 cap_mg='Business app nirmikkunnathin munp enthokke chodikkanam enn ariyaamo? Features-um maintenance-um munkootti charcha cheyyuka. Samshayangalkk comment cheyyoo.')

duo('apd150', 'nri_business', 'A', 'hotellobby', 'ആപ്പ് നിർമ്മാണ സമയം\nഎങ്ങനെ?', [('A', 'wide', 'ജെയ്സൺ, ഒരു ബിസിനസ് ആപ്പ് ഉണ്ടാക്കാൻ എത്ര സമയമെടുക്കും?'), ('V', 'V', 'നീതൂ, പ്രോജക്റ്റിന്റെ ഫീച്ചറുകളും ആവശ്യങ്ങളും അനുസരിച്ചാണ് സമയം മാറുന്നത്.'), ('A', 'A', 'എല്ലാ ആപ്പുകൾക്കും ഒരുപോലെ അല്ലേ?'), ('V', 'wide', 'അല്ല, സ്\u200cക്രീനുകളുടെ എണ്ണവും ഡിസൈനും സമയത്തെ സ്വാധീനിക്കും.'), ('V', 'V', 'അതുകൊണ്ട് കൃത്യമായ പ്ലാനിംഗ് ആദ്യം വേണം.'), ('A', 'wide', 'ആദ്യം ഫീച്ചറുകൾ ലിസ്റ്റ് ചെയ്യാം.')],
 'ആവശ്യങ്ങൾ നിർണ്ണയിച്ച്\nസമയം പ്ലാൻ ചെയ്യൂ.', topics.CTAS['app'][0], theme='faq',
 cap_ml='ആപ്പ് നിർമ്മാണത്തിന് എത്ര സമയമെടുക്കും എന്ന ചോദ്യത്തിന് ഉത്തരം ഫീച്ചറുകളിലും ഡിസൈനിലുമാണ്. പ്രോജക്റ്റ് പ്ലാനിംഗ് ആണ് പ്രധാനം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='App development timelines depend on your project features and screens. Planning ahead is crucial. Comment to learn more.',
 cap_mg='App nirmaanathin ethra samayametukkum ennulla chodyathin uthram features-ilum design-ilumaanu. Project planning aanu pradhaanam. Kooduthal vivarangalkk comment cheyyoo.')

duo('apd151', 'clinic', 'B', 'teashop', 'വെബ്\u200cസൈറ്റോ ആപ്പോ\nഏതാണ് നല്ലത്?', [('A', 'wide', 'വിഷ്ണൂ, ക്ലിനിക്കിന് വെബ്\u200cസൈറ്റ് ആണോ അതോ മൊബൈൽ ആപ്പ് ആണോ അനുയോജ്യം?'), ('V', 'V', 'അനൂ, രോഗികൾക്ക് വിവരങ്ങൾ അറിയാൻ വെബ്\u200cസൈറ്റോ പിഡബ്ല്യുഎയോ മതിയകും.'), ('A', 'A', 'ഡൗൺലോഡ് ചെയ്യേണ്ട കാര്യമില്ല അല്ലേ?'), ('V', 'wide', 'അതേ, ദിവസവും ഉപയോഗിക്കേണ്ട ഫീച്ചറുകൾ ഉണ്ടെങ്കിൽ മാത്രം ആപ്പ് ചെയ്യുക.'), ('V', 'V', 'സ്റ്റോർ രജിസ്ട്രേഷനും അപ്\u200cഡേറ്റുകളും ആപ്പിന് അത്യാവശ്യമാണ്.'), ('A', 'wide', 'എന്നാൽ ക്ലിനിക്കിന് വെബ്\u200cസൈറ്റ് തന്നെ ആദ്യം പരീക്ഷിക്കാം.')],
 'ആവശ്യം തിരിച്ചറിഞ്ഞ് മാത്രം\nആപ്പ് തിരഞ്ഞെടുക്കൂ.', topics.CTAS['app'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ക്ലിനിക്കിന് വെബ്\u200cസൈറ്റ് മതിയോ അതോ ആപ്പ് വേണമോ? ഉപയോഗം തിരിച്ചറിഞ്ഞു വേണം തീരുമാനം എടുക്കാൻ. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Should your clinic get a website or a mobile app? Choose based on how often your patients interact with it. Comment to know more.',
 cap_mg='Ningalude clinic-in website mathiyo atho app venamo? Upayogam thiricharinju venam theerumanam edukkan. Samshayangalkk comment cheyyoo.')

