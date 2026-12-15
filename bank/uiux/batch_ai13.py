# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd051', 'app_owner', 'B', 'office', 'യുഐയും യുഎക്സും തമ്മിലുള്ള\nപ്രധാന വ്യത്യാസം എന്താണ്?', [('A', 'wide', 'രാഹുലേ, യുഐയും യുഎക്സും രണ്ടും ഒന്നല്ലേ, എന്താണ് വ്യത്യാസം?'), ('V', 'V', 'നേഹേ, യുഐ എന്നാൽ സ്ക്രീനിന്റെ ഭംഗിയാണ്, യുഎക്സ് എന്നാൽ ഉപയോഗിക്കാനുള്ള എളുപ്പമാണ്.'), ('A', 'A', 'ഭംഗിയുള്ള ആപ്പ് മാത്രം പോരേ ബിസിനസിന്?'), ('V', 'wide', 'പോരാ, ഉപയോഗിക്കാൻ ബുദ്ധിമുട്ടാണെങ്കിൽ ആളുകൾ ആപ്പ് ഉപേക്ഷിച്ചു പോകും.'), ('V', 'V', 'വാങ്ങാനുള്ള സ്റ്റെപ്പുകൾ കുറയ്ക്കുന്നതാണ് നല്ല യുഎക്സ്.'), ('A', 'wide', 'മനസ്സിലായി, എളുപ്പത്തിൽ കാര്യങ്ങൾ നടക്കുന്നതാണ് പ്രധാനം.')],
 'ഭംഗി മാത്രം പോരാ\nഉപയോഗിക്കാൻ എളുപ്പമാവണം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ യുഐയും യുഎക്സും കൃത്യമായി മനസ്സിലാക്കുക. ഉപഭോക്താക്കൾക്ക് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുന്ന ഡിസൈനാണ് ആവശ്യം. നിങ്ങളുടെ ബിസിനസ്സ് ആപ്പിന് ഏതാണ് പ്രധാനം?',
 cap_en='Understand the real difference between UI and UX for your mobile app. Easy navigation brings more happy customers. Is your app user friendly?',
 cap_mg='App design cheyyumbol UI-um UX-um vyakthamayi manassilaakkuka. Upabhokthaakkalkku eluppathil upayogikkaan pattunna design aanu aavashyam. Ningalude business app-in ethaanu pradhaanam?')

duo('uxd052', 'startup_founder', 'B', 'cafe', 'നല്ല ഡിസൈൻ എന്നാൽ\nകളർ മാത്രമല്ല എന്ന് അറിയാമോ?', [('A', 'wide', 'റോഷാ, നല്ല കളറുകൾ കൊടുത്താൽ ആപ്പ് ഡിസൈൻ മികച്ചതാകുമോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, കളർ മാത്രം പോരാ, ഫോണ്ട് വലുപ്പവും ബട്ടണുകളുടെ സ്ഥാനവും പ്രധാനമാണ്.'), ('A', 'A', 'വെറുതെ കാണാൻ ഭംഗി ഉണ്ടായാൽ പോരേ?'), ('V', 'wide', 'ചെറിയ ഫോണുകളിലും വ്യക്തമായി വായിക്കാൻ സാധിക്കണം.'), ('V', 'V', 'എല്ലാ സ്ക്രീനിലും ഒരുപോലെ കാണാൻ സാധിക്കുന്നതാണ് നല്ല ഡിസൈൻ.'), ('A', 'wide', 'എന്നാൽ ഡിസൈൻ ചെയ്യുമ്പോൾ ഇക്കാര്യങ്ങൾ ശ്രദ്ധിക്കാം.')],
 'കളറുകൾ മാത്രമല്ല\nവ്യക്തതയാണ് പ്രധാനം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പുകളും വെബ്സൈറ്റുകളും ഡിസൈൻ ചെയ്യുമ്പോൾ കളർ മാത്രമല്ല നോക്കേണ്ടത്. ചെറിയ ഫോണുകളിലും വായിക്കാൻ പറ്റുന്ന രീതിയിൽ ഡിസൈൻ ചെയ്യുക. നിങ്ങളുടെ ഡിസൈൻ എല്ലാവർക്കും അനുയോജ്യമാണോ?',
 cap_en='Good design is more than just attractive colors and visuals. Readability on smaller phones is essential for good user experience. Is your design mobile friendly?',
 cap_mg='App-ukalum website-ukalum design cheyyumbol colour maathramalla nokkendath. Cheriya phonukalilum vaayikkaan pattunna reethiyil design cheyyuka. Ningalude design ellaavarkkum anuyogyamaano?')

duo('uxd053', 'product_team', 'A', 'teashop', 'അമ്മമ്മക്കും ഉപയോഗിക്കാൻ പറ്റുന്ന\nആപ്പ് ഉണ്ടാക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, പ്രായമായവർക്കും എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുന്ന ആപ്പ് എങ്ങനെ ഉണ്ടാക്കാം?'), ('V', 'V', 'അനൂ, വലിയ അക്ഷരങ്ങളും വ്യക്തമായ ബട്ടണുകളും കൊടുക്കുന്നതാണ് ഇതിന്റെ ആദ്യ പടി.'), ('A', 'A', 'ചെറിയ സ്ക്രീനിൽ ഇതൊക്കെ കൊള്ളുമോ?'), ('V', 'wide', 'ആവശ്യമില്ലാത്ത കാര്യങ്ങൾ ഒഴിവാക്കി പ്രധാന വിവരങ്ങൾ മാത്രം നൽകണം.'), ('V', 'V', 'കുറഞ്ഞ സ്റ്റെപ്പുകളിൽ കാര്യം നടക്കുന്നതാണ് നല്ല യുഎക്സ്.'), ('A', 'wide', 'ഇനി മുതൽ ആപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ ലളിതമാക്കാം.')],
 'എല്ലാവർക്കും എളുപ്പത്തിൽ\nഉപയോഗിക്കാൻ സാധിക്കണം', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='പ്രായമായവർക്കും എളുപ്പത്തിൽ കാര്യങ്ങൾ ചെയ്യാൻ പറ്റുന്നതാവണം നല്ല ഡിസൈൻ. ലളിതമായ ഡിസൈൻ കൂടുതൽ ആളുകളിലേക്ക് എത്താൻ സഹായിക്കും. നിങ്ങളുടെ ആപ്പ് എല്ലാവർക്കും ഉപയോഗിക്കാൻ പറ്റുന്നുണ്ടോ?',
 cap_en='A great app interface can be used easily by older adults too. Simplicity in design ensures maximum user reach. How simple is your app flow?',
 cap_mg='Praayamayavarkkum eluppathil kaaryangal cheyyaan pattunnathaavanam nalla design. Lalithamaaya design kooduthal aalukalilekku ethaan sahaayikkum. Ningalude app ellaavarkkum upayogikkaan pattunnundo?')

duo('uxd055', 'startup_founder', 'B', 'classroom', 'ഏത് ഡിസൈൻ വേണമെന്ന്\nഎങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റിന് ഏത് തരത്തിലുള്ള ഡിസൈനാണ് അനുയോജ്യം?'), ('V', 'V', 'നിമ്മീ, നിങ്ങളുടെ ഉപഭോക്താക്കൾ ആരാണെന്ന് നോക്കി വേണം തീരുമാനിക്കാൻ.'), ('A', 'A', 'എല്ലാ ബിസിനസിനും ഒരേതരം ഡിസൈൻ പോരേ?'), ('V', 'wide', 'അല്ല, ബിസിനസ്സ് രീതി അനുസരിച്ച് ലേഔട്ടും ഫീച്ചറുകളും മാറും.'), ('V', 'V', 'ഡിസൈനറോട് നിങ്ങളുടെ ആവശ്യങ്ങൾ കൃത്യമായി വ്യക്തമാക്കുക.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായ പ്ലാനോടെ ഡിസൈൻ ചെയ്യാം.')],
 'ഉപഭോക്താവിനെ അറിഞ്ഞ്\nഡിസൈൻ ചെയ്യൂ', topics.CTAS['uiux'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിനും ടാർഗെറ്റ് ഓഡിയൻസിനും അനുയോജ്യമായ ഡിസൈൻ തിരഞ്ഞെടുക്കുക. ആവശ്യങ്ങൾ മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് ഡിസൈൻ കൂടുതൽ മികച്ചതാക്കും. നിങ്ങളുടെ വെബ്സൈറ്റ് ഡിസൈൻ കൃത്യമാണോ?',
 cap_en='Choose a website design based on your business type and target audience. Clear requirements lead to better outcomes. Is your design matching your audience?',
 cap_mg='Ningalude business-inum target audience-inum anuyogyamaaya design thiranjeduppuka. Aavashyangal munkootti manassilaakkunnath design kooduthal mikachathaakkum. Ningalude website design krithyamaano?')

