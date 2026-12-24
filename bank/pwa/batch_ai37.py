# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd155', 'startup', 'A', 'office', 'ഐഫോണിൽ പിഡബ്ല്യുഎ\nനോട്ടിഫിക്കേഷൻ വരുമോ?', [('A', 'wide', 'രാഹുലേ, ഐഫോൺ ഉപയോഗിക്കുന്നവർക്ക് പിഡബ്ല്യുഎ വഴി നോട്ടിഫിക്കേഷൻ അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, ഐഒഎസ് 16.4 മുതൽ ഇൻസ്റ്റാൾ ചെയ്ത പിഡബ്ല്യുഎ വഴി വെബ് പുഷ് നോട്ടിഫിക്കേഷൻ വരും.'), ('A', 'A', 'അപ്പോൾ ഐഫോണിലും സപ്പോർട്ട് ചെയ്യുമല്ലേ?'), ('V', 'wide', 'അതെ, സ്ക്രീനിൽ ഇൻസ്റ്റാൾ ചെയ്താൽ നോട്ടിഫിക്കേഷനുകൾ അയക്കാം.'), ('V', 'V', 'ആൻഡ്രോയിഡിലും ഐഫോണിലും ഒരേപോലെ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ തുടക്കത്തിൽ ഇത് തന്നെ ഉപയോഗിക്കാം.')],
 'ഐഫോണിലും ആൻഡ്രോയിഡിലും\nനോട്ടിഫിക്കേഷൻ സുഗമമായി അയക്കാം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഐഫോൺ ഉപയോക്താക്കൾക്കും ഇപ്പോൾ പിഡബ്ല്യുഎ വഴി നോട്ടിഫിക്കേഷനുകൾ അയക്കാൻ കഴിയും. പുതിയ വേർഷനുകളിൽ ഇത് സപ്പോർട്ട് ചെയ്യും. സംശയങ്ങൾ അറിയാൻ പിഡബ്ല്യുഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Did you know iPhones now support web push notifications for installed PWAs? Perfect for engaging your startup customers. Comment PWA for details.',
 cap_mg='iPhone-il PWA push notification work cheyyumo? iOS 16.4 thottu push notification kittum. Kooduthal ariyaan PWA enn comment cheyyu.')

duo('pwd157', 'institute', 'B', 'classroom', 'എല്ലാ ഫോണിനും വേറെ\nആപ്പ് ചെയ്യേണ്ടതുണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ആൻഡ്രോയിഡിനും ഐഫോണിനും വേറെ വേറെ ആപ്പ് ഉണ്ടാക്കണോ?'), ('V', 'V', 'നിമ്മീ, അതിന്റെ ആവശ്യമില്ല, ഒരൊറ്റ പിഡബ്ല്യുഎ കോഡ് ഉണ്ടാക്കിയാൽ മതി.'), ('A', 'A', 'രണ്ട് സ്ഥലത്തും ഒരേപോലെ നടക്കുമോ?'), ('V', 'wide', 'കമ്പ്യൂട്ടറിലും ഫോണിലും ഒരേ വെബ്സൈറ്റ് വഴി ആപ്പ് പോലെ കിട്ടും.'), ('V', 'V', 'വേറെ വേറെ നിർമ്മിക്കാൻ നിൽക്കേണ്ട കാര്യമേയില്ല.'), ('A', 'wide', 'എന്നാൽ ഇത് പഠിച്ച് അനുയോജ്യമായത് ചെയ്യാം.')],
 'എല്ലാ ഡിവൈസിനും ഒരൊറ്റ\nപിഡബ്ല്യുഎ വെബ്സൈറ്റ് മതി', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഓരോ ഓപ്പറേറ്റിംഗ് സിസ്റ്റത്തിനും വെവ്വേറെ ആപ്പുകൾ നിർമ്മിച്ച് സമയം കളയേണ്ടതില്ല. ഒരൊറ്റ പിഡബ്ല്യുഎ വഴി എല്ലാ ഡിവൈസുകളിലും എത്തിക്കാം. പിഡബ്ല്യുഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='No need to build separate applications for iOS, Android, and Desktop. A single PWA runs everywhere seamlessly. Comment PWA to learn more.',
 cap_mg='Ella phone-num vere vere app venamo? Orutha PWA mathi ellathilum work cheyyaan. Kooduthal ariyaan PWA enn comment cheyyu.')

duo('pwt158', 'startup', 'A', 'office', '3 കാര്യം: PWA\nതുടങ്ങും മുൻപ് അറിയാൻ', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റ് പിഡബ്ല്യുഎ ആക്കും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം ആവശ്യമുള്ള ഫീച്ചറുകൾ എന്തൊക്കെ എന്ന് വ്യക്തമാക്കണം.'), ('A', 'A', 'ഫോൺ ആപ്പ് തന്നെ വേണമെന്ന് നിർബന്ധമുണ്ടോ?'), ('V', 'wide', 'ക്യാമറയും ലൊക്കേഷനും വലിയ രീതിയിൽ വേണ്ടെങ്കിൽ പിഡബ്ല്യുഎ മതി.'), ('V', 'V', 'അതുപോലെ ആപ്പിലെ പേജുകളുടെ എണ്ണവും നിർമ്മാണ ഘടനയെ ബാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് ചോദിച്ച് മനസ്സിലാക്കി ചെയ്യാം.')],
 'ആവശ്യങ്ങൾ വ്യക്തമാക്കി\nകൃത്യമായി തിരഞ്ഞെടുക്കൂ', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റുകൾ പിഡബ്ല്യുഎ ആയി ചെയ്യും മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ അറിയുക. നിങ്ങളുടെ ഫീച്ചറുകൾ തീരുമാനിച്ച ശേഷം മാത്രം ആരംഭിക്കുക. പിഡബ്ല്യുഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 crucial factors to evaluate before developing a PWA for your startup. Features determine the right fit. Comment PWA to get expert guidance.',
 cap_mg='Website PWA aakkum munpu ee 3 kaaryangal ariyoo. Feature-ukal nokki maathram theermaanikkaam. Kooduthal ariyaan PWA enn comment cheyyu.')

