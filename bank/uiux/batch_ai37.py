# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd175', 'product_team', 'A', 'office', 'യുഐ-ഉം യുഎക്സ്-ഉം തമ്മിൽ\nഎന്താണ് പ്രധാന വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ആപ്പിൽ യുഐ നന്നായി ചെയ്താൽ യുഎക്സ് ശരിയാകുമോ?'), ('V', 'V', 'നേഹേ, യുഐ എന്നാൽ കാണുന്ന ഭംഗിയാണ്, യുഎക്സ് എന്നാൽ ഉപയോഗിക്കാനുള്ള എളുപ്പമാണ്.'), ('A', 'A', 'അപ്പോൾ ഭംഗിയുള്ള ആപ്പ് ആളുകൾ ഉപയോഗിക്കില്ലേ?'), ('V', 'wide', 'ചെറിയ ഫോണിൽ അക്ഷരങ്ങൾ വായിക്കാൻ പറ്റിയില്ലെങ്കിൽ ആളുകൾ ആപ്പ് ക്ലോസ് ചെയ്യും.'), ('V', 'V', 'ആവശ്യമായ ബട്ടണുകൾ വ്യക്തമായി കൊടുത്താലേ ആളുകൾ എളുപ്പത്തിൽ കാര്യങ്ങൾ ചെയ്യൂ.'), ('A', 'wide', 'ഇനി ഡിസൈൻ ചെയ്യുമ്പോൾ രണ്ടു കാര്യവും ശ്രദ്ധിക്കാം.')],
 'നല്ല യുഎക്സ് വേണം\nആപ്പ് വിജയിക്കാൻ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ആപ്പിൽ യുഐ മാത്രമല്ല നല്ല യുഎക്സ് കൂടി ആവശ്യമാണ്. ആപ്പ് ഉപയോഗിക്കാൻ എളുപ്പമാകുമ്പോഴാണ് ഉപഭോക്താക്കൾ സംതൃപ്തരാകുന്നത്. നിങ്ങളുടെ ആപ്പിൽ ഏതാണ് കൂടുതൽ ശ്രദ്ധിക്കേണ്ടത്?',
 cap_en='Learn the main difference between UI and UX for your business app. Good usability keeps customers engaged. Which one do you focus on more?',
 cap_mg='Ningalude app-il UI maathramalla nalla UX koodi aavashyamaanu. App use cheyyaan eluppamakkumbol aanu customers happy aavunnath. Ningalude app-il edhaanu kooduthal nokkunnath?')

duo('uxd176', 'nri_business', 'A', 'gulfoffice', 'പ്രായമായവർക്കും എളുപ്പത്തിൽ\nഉപയോഗിക്കാൻ ആപ്പ് ഡിസൈൻ ചെയ്യാം', [('A', 'wide', 'ആസിഫേ, പ്രായമായവർക്ക് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുന്ന ആപ്പ് ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, അതിന് ലളിതമായ യുഎക്സ് ഡിസൈൻ നൽകിയാൽ മതി.'), ('A', 'A', 'അതിന് പ്രധാനമായും എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'വലിയ അക്ഷരങ്ങളും വ്യക്തമായ ബട്ടണുകളും കൊടുത്ത് സ്റ്റെപ്പുകൾ കുറയ്ക്കണം.'), ('V', 'V', 'ഏത് ഫോണിലും പെട്ടെന്ന് മനസ്സിലാകുന്ന ലേഔട്ട് ആയിരിക്കണം.'), ('A', 'wide', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന എന്റെ ഫ്രണ്ടിന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='എല്ലാവർക്കും എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ കഴിയുന്ന ആപ്പ് ഡിസൈൻ ബിസിനസ് വളർച്ചയ്ക്ക് വളരെ അത്യാവശ്യമാണ്. വ്യക്തമായ ലേഔട്ടും വലിയ അക്ഷരങ്ങളും ഇതിന് സഹായിക്കും. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Designing an app that is easy for everyone to use helps grow your business. Clear layouts and readable text make a big difference. Send this to a friend starting a business.',
 cap_mg='Ellaavarkkum eluppathil use cheyyaan pattunna app design business-inu aavashyamaanu. Clear layout-um valiya letters-um ithinu sahaayikkum. Puthiya business thudangunna koottukaaranu ithu ayachu kodukkoo.')

duo('uxd177', 'website_owner', 'A', 'cafe', 'വെബ്സൈറ്റ് ഡിസൈനിൽ നിറങ്ങൾ\nമാത്രം നോക്കിയാൽ മതിയോ?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റ് ആകർഷകമാക്കാൻ നല്ല നിറങ്ങൾ നൽകിയാൽ പോരെ?'), ('V', 'V', 'ആൽവിനേ, നിറം മാത്രം പോരാ, ഉപഭോക്താവിന് കാര്യങ്ങൾ എളുപ്പത്തിൽ കണ്ടെത്താൻ സാധിക്കണം.'), ('A', 'A', 'ലേഔട്ട് അത്രയും പ്രധാനമാണോ?'), ('V', 'wide', 'അതെ, ചെറിയ സ്ക്രീനിലും ടെക്സ്റ്റ് വ്യക്തമായി വായിക്കാൻ കഴിയണം.'), ('V', 'V', 'ക്ലിക്ക് ചെയ്യേണ്ട ബട്ടണുകൾ എളുപ്പത്തിൽ കണ്ടെത്താൻ സാധിക്കണം.'), ('A', 'wide', 'ഇനി ഡിസൈൻ ചെയ്യുമ്പോൾ ലേഔട്ടും ശ്രദ്ധിക്കാം.')],
 'ലളിതമായ ഡിസൈൻ\nമികച്ച ഉപഭോക്തൃ അനുഭവം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഒരു നല്ല വെബ്സൈറ്റ് ഡിസൈൻ എന്നാൽ നിറങ്ങൾ മാത്രമല്ല. ഉപഭോക്താക്കൾക്ക് കാര്യങ്ങൾ എളുപ്പത്തിൽ കണ്ടെത്താൻ സാധിക്കുന്ന ലേഔട്ട് വേണം. നിങ്ങളുടെ വെബ്സൈറ്റിൽ ലേഔട്ട് ലളിതമാണോ?',
 cap_en='Good website design is not just about attractive colors. Easy navigation and readable text matter most for users. Is your website layout user friendly?',
 cap_mg='Oru nalla website design ennaal colours maathramalla. Customers-inu kaaryangal eluppathil kandethaan pattunna layout venam. Ningalude website layout simple aano?')

duo('uxd179', 'website_owner', 'A', 'teashop', 'ഫോൺ സ്ക്രീനിൽ വെബ്സൈറ്റ്\nകൃത്യമായി കാണുന്നുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, ഫോണിൽ തുറക്കുമ്പോൾ വെബ്സൈറ്റ് ലേഔട്ട് മാറുന്നു, ഇത് എന്തുകൊണ്ടാണ്?'), ('V', 'V', 'അനൂ, ചെറിയ ഫോണുകൾക്ക് അനുയോജ്യമായ യുഎക്സ് ഡിസൈൻ ചെയ്യാത്തതുകൊണ്ടാണ്.'), ('A', 'A', 'അതിന് എന്താണ് പരിഹാരം?'), ('V', 'wide', 'എല്ലാ സ്ക്രീനിലും വ്യക്തമായി കാണുന്ന റെസ്പോൺസീവ് ഡിസൈൻ ചെയ്യണം.'), ('V', 'V', 'ടെക്സ്റ്റും ബട്ടണുകളും സ്ക്രീനിന് അനുസരിച്ച് സ്വയം ക്രമീകരിക്കപ്പെടും.'), ('A', 'wide', 'എങ്കിൽ മൊബൈൽ വ്യൂ കൂടി പരിശോധിക്കാം.')],
 'മൊബൈൽ ഡിസൈൻ\nബിസിനസിന് പ്രധാനം', topics.CTAS['uiux'][0], theme='new',
 cap_ml='മൊബൈൽ ഫോണുകളിൽ നിങ്ങളുടെ വെബ്സൈറ്റ് കൃത്യമായി കാണുന്നത് ബിസിനസിന് വളരെ പ്രധാനമാണ്. റെസ്പോൺസീവ് ഡിസൈൻ എല്ലാ സ്ക്രീനുകളിലും വായനാസുഖം നൽകുന്നു. നിങ്ങളുടെ വെബ്സൈറ്റ് ഫോണിൽ പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='Ensuring your website works smoothly on mobile devices is key for business. Responsive design adjusts elements for all screens. Have you tested your mobile layout?',
 cap_mg='Mobile phone-ukalil ningalude website nannayi kaanunnath business-inu valare pradhaanamatu. Responsive design ellaa screens-ilum nallathaanu. Ningalude website mobile-il check cheythitto?')

