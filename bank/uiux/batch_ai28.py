# uiux: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd125', 'app_owner', 'A', 'office', 'യുഐയും യുഎക്സും തമ്മിലുള്ള\nയഥാർത്ഥ മാറ്റം എന്താണ്?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കാൻ നോക്കുമ്പോൾ ഈ യുഐയും യുഎക്സും ഒരേ കാര്യമാണോ?'), ('V', 'V', 'നേഹേ, അല്ല, യുഐ എന്നാൽ ആപ്പ് കാണാൻ എങ്ങനെയുണ്ട് എന്നതാണ്, അതായത് ലുക്ക്.'), ('A', 'A', 'അപ്പോൾ യുഎക്സ് എന്ന് പറയുന്നത് എന്താണ്?'), ('V', 'wide', 'ഒരു കാര്യം ആപ്പിൽ ചെയ്യാൻ എത്ര എളുപ്പമാണ് എന്നതാണ് യുഎക്സ്.'), ('V', 'V', 'നല്ല നിറം ഉണ്ടായതുകൊണ്ട് മാത്രം കാര്യമില്ല, ബട്ടണുകൾ കൃത്യമായിരിക്കണം.'), ('A', 'wide', 'അതായത് ഭംഗി മാത്രം പോരാ, ഉപയോഗിക്കാൻ എളുപ്പവും വേണം അല്ലേ?')],
 'ലുക്ക് മാത്രമല്ല\nഎളുപ്പവും പ്രധാനം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ആപ്പ് കാണാൻ ഭംഗിയുള്ളത് കൊണ്ട് മാത്രം ആളുകൾ ഉപയോഗിക്കണമെന്നില്ല. യുഐയും യുഎക്സും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കി ബിസിനസ് പ്ലാൻ ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en="Understand the difference between UI and UX for your business app. Aesthetics alone won't keep users engaged. What is your biggest doubt about app design?",
 cap_mg='Nalla look undayathukondu mathram aappu vijayikkilla. UI-um UX-um thammilulla vyathyasam enthanu? Ningalude doubts comment cheyyoo.')

duo('uxd127', 'website_owner', 'B', 'home', 'കോഡിംഗിന് മുൻപ് എന്തിന്\nഫിഗ്മ പ്രോട്ടോടൈപ്പ് ചെയ്യണം?', [('A', 'wide', 'അരുണേ, വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ നേരെ കോഡ് ചെയ്താൽ പോരേ, എന്തിനാണ് ഈ പ്രോട്ടോടൈപ്പ്?'), ('V', 'V', 'സ്നേഹേ, കോഡിംഗിന് മുൻപ് ഡിസൈൻ എങ്ങനെയിരിക്കും എന്ന് കാണാനാണ് ഫിഗ്മ ഉപയോഗിക്കുന്നത്.'), ('A', 'A', 'അതുകൊണ്ട് പ്രത്യേകിച്ച് ലാഭം ഉണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, കോഡ് ചെയ്ത ശേഷം മാറ്റം വരുത്തുന്നതിനേക്കാൾ മുൻകൂട്ടി കാണുന്നതാണ് നല്ലത്.'), ('V', 'V', 'ബട്ടണുകൾ എവിടെ വേണം എന്നത് ക്ലിക്ക് ചെയ്ത് നോക്കി തന്നെ തീരുമാനിക്കാം.'), ('A', 'wide', 'അപ്പോൾ പണിയും സമയവും ലാഭിക്കാൻ ഇത് സഹായിക്കും അല്ലേ?')],
 'മുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ\nനഷ്ടം ഒഴിവാക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മാണം തുടങ്ങുന്നതിന് മുൻപ് ഡിസൈൻ പ്രോട്ടോടൈപ്പ് ചെയ്യുന്നത് വലിയ മാറ്റങ്ങൾ വരുത്താൻ സഹായിക്കും. ഇത് നിങ്ങളുടെ സമയവും പണവും ലാഭിക്കും. നിങ്ങളുടെ അടുത്ത പ്രോജക്റ്റിൽ ഇത് പരീക്ഷിക്കൂ.',
 cap_en='Why a Figma prototype is essential before you start coding your website. It saves time and prevents costly reworks later. Have you tried prototyping before building?',
 cap_mg='Coding thudangum munpu design urappikkan Figma prototype sahayikkum. Samayam labhikkan ithu nallathalle? Ningalude abhiprayam parayoo.')

duo('uxd128', 'app_owner', 'A', 'teashop', 'ആപ്പ് ഡിസൈൻ\nഎപ്പോൾ മാറ്റണം?', [('A', 'wide', 'വിഷ്ണൂ, പഴയ ആപ്പ് ഡിസൈൻ മാറ്റാൻ സമയമായോ എന്ന് എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'V', 'അനൂ, ഉപഭോക്താക്കൾക്ക് ഒരു കാര്യം ചെയ്യാൻ കൂടുതൽ സമയം എടുക്കുന്നുണ്ടെങ്കിൽ മാറ്റണം.'), ('A', 'A', 'വേറെ എന്തെങ്കിലും സൂചനകൾ ഉണ്ടോ?'), ('V', 'wide', 'പുതിയ ആൻഡ്രോയ്ഡ് ഐഒഎസ് വേർഷനുകളിൽ ഡിസൈൻ വ്യക്തമല്ലെങ്കിലും ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഫോണുകൾ മാറുമ്പോൾ ലേഔട്ടുകൾ കൃത്യമായി വരുന്നുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'wide', 'അതായത് ടെക്നോളജി മാറുന്നതിനനുസരിച്ച് ഡിസൈനും അപ്ഡേറ്റ് ചെയ്യണം.')],
 'കാലത്തിനനുസരിച്ച്\nഡിസൈൻ പുതുക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ആപ്പ് ഡിസൈൻ കാലഹരണപ്പെട്ടതാണോ? ഉപഭോക്താക്കളുടെ സൗകര്യം കണക്കിലെടുത്ത് ഡിസൈനിൽ മാറ്റങ്ങൾ വരുത്തേണ്ടത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ ആപ്പ് ചെക്ക് ചെയ്യാൻ സമയമായി.',
 cap_en="When is the right time to update your app's design? If users are struggling, it's time for a change. Is your app's design still relevant today?",
 cap_mg='App design eppozhanu mattendath? Upayogikkan budhimuttundengil mattam varuthanam. Ningalude app update cheyyarayo?')

duo('uxt129', 'startup_founder', 'B', 'shop', '3 കാര്യം:\nമികച്ച യുഎക്സ് ലഭിക്കാൻ', [('A', 'wide', 'സുരേഷേ, പുതിയ ഷോപ്പിന് വേണ്ടി സൈറ്റ് ചെയ്യുമ്പോൾ നല്ല യുഎക്സ് കിട്ടാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം, എല്ലാ പേജുകളിലും ഒരേ പോലെയുള്ള ലേഔട്ട് ഉപയോഗിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ബട്ടണുകൾ തമ്മിൽ കൃത്യമായ അകലം വേണം, അടുത്തടുത്ത് വരുന്നത് ഒഴിവാക്കാം.'), ('V', 'V', 'മൂന്നാമതായി, ഫോണ്ട് വലിപ്പം എല്ലാവർക്കും വായിക്കാൻ പറ്റുന്നതാകണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ സൈറ്റ് കൂടുതൽ സിമ്പിൾ ആകുമല്ലോ.')],
 'ഷോപ്പ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പിന് മികച്ച യുഎക്സ് നൽകാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ലളിതമായ ഡിസൈൻ കൂടുതൽ ഉപഭോക്താക്കളെ ആകർഷിക്കും. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 tips for better UX for your online shop. Consistency and readability are key to user satisfaction. Send this to a friend starting a new shop.',
 cap_mg='Online shop thudangumpol ee 3 karyangal shraddhikkyuka. Nalla design business valarthum. Puthiya shop thudangunna suhruthinu ithu ayachyukodukkuka.')

