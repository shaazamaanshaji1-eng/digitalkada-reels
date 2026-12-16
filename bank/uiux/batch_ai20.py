# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd090', 'app_owner', 'A', 'office', 'യുഐയും യുഎക്സും വ്യത്യാസം എന്താണ്?', [('A', 'wide', 'രാഹുലേ, മച്ചാനേ, ആപ്പ് ഡിസൈനിൽ യുഐയും യുഎക്സും ഒന്നാണോ?'), ('V', 'V', 'നേഹേ, അല്ല, യുഐ എന്നാൽ കാണാൻ എങ്ങനെയുണ്ട് എന്നാണ്.'), ('A', 'A', 'അപ്പോൾ യുഎക്സ് എന്ന് പറയുന്നത് എന്താണ്?'), ('V', 'wide', 'കാര്യങ്ങൾ എത്ര എളുപ്പത്തിൽ ചെയ്യാൻ പറ്റുന്നു എന്നതാണ് യുഎക്സ്.'), ('V', 'V', 'വലിയ അക്ഷരങ്ങളും കുറഞ്ഞ സ്റ്റെപ്പുകളും ഉണ്ടെങ്കിൽ നല്ല യുഎക്സ് കിട്ടും.'), ('A', 'wide', 'ഇനി മുതൽ രണ്ടും മാറ്റി പറയില്ല.')],
 'ഡിസൈൻ ചെയ്യും മുൻപ്\nവ്യത്യാസം മനസ്സിലാക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ യുഐയും യുഎക്സും തമ്മിലുള്ള വ്യത്യാസം അറിയേണ്ടത് വളരെ പ്രധാനമാണ്. കാണാൻ ഭംഗിയുള്ളത് യുഐയും ഉപയോഗിക്കാൻ എളുപ്പമുള്ളത് യുഎക്സും ആണ്. നിങ്ങളുടെ ആപ്പിൽ ഏതിനാണ് മുൻഗണന നൽകുന്നത്?',
 cap_en='Learn the difference between UI and UX before building your app. UI is about looks, UX is about usability. What do you focus on most?',
 cap_mg='App design cheyyumbol UI-um UX-um thammil ulla vyathyaasam ariyeendathund. Kaanaan bhangiyullathu UI, upayogikkaan eluppamullathu UX. Ningalude app-il ethinaanu pradhaanyam?')

duo('uxd091', 'website_owner', 'B', 'cafe', 'നല്ല ഡിസൈൻ എന്നാൽ നല്ല കളറാണോ?', [('A', 'wide', 'റോഷാ, നല്ല കളർ കൊടുത്താൽ വെബ്സൈറ്റ് ഡിസൈൻ സൂപ്പർ ആകുമോ?'), ('V', 'V', 'ആൽവിനേ, അല്ല, നിറം മാത്രം നന്നായാൽ നല്ല ഡിസൈൻ ആകില്ല.'), ('A', 'A', 'പിന്നെന്താണ് പ്രധാനമായി നോക്കേണ്ടത്?'), ('V', 'wide', 'ചെറിയ ഫോണിലും വരികൾ വ്യക്തമായി വായിക്കാൻ കഴിയണം.'), ('V', 'V', 'ബട്ടണുകൾ പെട്ടെന്ന് കാണാനും ക്ലിക്ക് ചെയ്യാനും സാധിക്കണം.'), ('A', 'wide', 'മനസ്സിലായി, ലേഔട്ടിനാണ് പ്രാധാന്യം എന്ന് ഇനി നോക്കാം.')],
 'ഭംഗി മാത്രം പോരാ\nഉപയോഗവും വേണം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ഡിസൈൻ മാറ്റുമ്പോൾ കളർ മാത്രം നോക്കിയാൽ പോരാ. ഫോണിൽ വ്യക്തമായി വായിക്കാനും ബട്ടണുകൾ അമർത്താനും കഴിയണം. പുതിയ ഡിസൈൻ ചിന്തകൾ മാറ്റാൻ സഹായിക്കുമോ?',
 cap_en='Good design is more than just pretty colors. Readability and easy navigation on small screens are key. Planning a website layout redesign soon?',
 cap_mg='Website design maattumbol colour maathram nokkiyaal poora. Phone-il vyakthamaayi vaayikkaanum buttons amarthaanum kazhiyanam. Puthiya design chinthakal maattaan sahaayikkumo?')

duo('uxd093', 'product_team', 'A', 'office', 'കോഡിംഗിന് മുൻപ് പ്രോട്ടോടൈപ്പ് വേണോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ബിൽഡ് ചെയ്യും മുൻപ് ഫിഗ്മ പ്രോട്ടോടൈപ്പ് ചെയ്യണോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, പ്രോട്ടോടൈപ്പ് ചെയ്താൽ മാറ്റങ്ങൾ എളുപ്പത്തിൽ വരുത്താം.'), ('A', 'A', 'അത് ചെയ്യ തിരുന്നാൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'നേരെ കോഡ് ചെയ്താൽ പിന്നീട് മാറ്റാൻ വലിയ സമയം വേണം.'), ('V', 'V', 'ബട്ടണുകളും പേജുകളും ക്ലിക്ക് ചെയ്ത് ടെസ്റ്റ് ചെയ്യാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ ആദ്യം തന്നെ പ്രോട്ടോടൈപ്പ് റെഡിയാക്കാം.')],
 'കോഡിംഗിന് മുൻപ്\nപ്രോട്ടോടൈപ്പ് ചെയ്യൂ', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ആപ്പ് ബിൽഡ് ചെയ്യുന്നതിന് മുൻപ് ഫിഗ്മയിൽ പ്രോട്ടോടൈപ്പ് ഉണ്ടാക്കി ടെസ്റ്റ് ചെയ്യുന്നത് സമയം ലാഭിക്കും. പിന്നീട് കോഡിൽ മാറ്റങ്ങൾ വരുത്തുന്നത് ബുദ്ധിമുട്ടാണ്. നിങ്ങളുടെ ടീം പ്രോട്ടോടൈപ്പ് ചെയ്യാറുണ്ടോ?',
 cap_en='Testing a clickable prototype in Figma before writing code saves huge effort later. Changing live code is costly and slow. Does your product team prototype first?',
 cap_mg='App build cheyyunnathinu munpu Figma-yil prototype undaakki test cheyyunnathu samayam laabhikkum. Peennedu code-il maattangal varuthunnathu budhimuttaanu. Ningalude team prototype cheyyaarundo?')

duo('uxd094', 'nri_business', 'A', 'gulfoffice', 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്ത് ഉണ്ടോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിൽ പുതിയ ഷോപ്പ് തുടങ്ങുന്ന ഗൾഫിലെ സുഹൃത്തിന് ഡിസൈൻ ഉപദേശം കൊടുക്കണോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, തുടക്കത്തിൽ തന്നെ നല്ല ലേഔട്ട് പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'പ്രധാനമായി എന്താണ് അവരോട് പറയേണ്ടത്?'), ('V', 'wide', 'വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ ചെറിയ ഫോണിലും വ്യക്തമാണോ എന്ന് നോക്കാൻ പറയൂ.'), ('V', 'V', 'വ്യക്തമായ ചിത്രങ്ങളും കുറെ സ്റ്റെപ്പുകൾ ഇല്ലാത്ത ഫോമും നൽകാൻ പറയുക.'), ('A', 'wide', 'ഈ വിവരം ഞാൻ ഇപ്പോൾ തന്നെ സുഹൃത്തിന് അയക്കാം.')],
 'ഷോപ്പ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='പുതിയ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്ന ഗൾഫിലെ സുഹൃത്തുക്കൾ അറിയാൻ. ചെറിയ ഫോണിൽ വെബ്സൈറ്റ് നന്നായി കാണുന്ന തരത്തിൽ നല്ല യുഎക്സ് നൽകുക. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന ഗൾഫിലെ സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Crucial design tips for non-resident friends starting a new online shop in Kerala. Simple forms and mobile readable screens matter. Send this to a friend starting a shop!',
 cap_mg='Puthiya online shop thudangunna Gulf-ile suhruthoorthukkal ariyaan. Cheriya phone-il website nannaayi kaanunna thareethil nalla UX nalkuka. Puthiya shop thudangunna Gulf-ile suhruthinu ithu ayakkoo.')

duo('uxd095', 'website_owner', 'B', 'shop', 'വെബ്സൈറ്റ് ഡിസൈൻ പെട്ടെന്ന് മാറ്റാമോ?', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റ് ഡിസൈൻ മാറ്റാൻ അധികം സമയം വേണോ?'), ('V', 'V', 'ബിനൂ, അത് പേജുകളുടെ എണ്ണവും ഫീച്ചറുകളും അനുസരിച്ച് മാറും.'), ('A', 'A', 'എങ്ങനെയാണ് അത് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'ഏതൊക്കെ ഫീച്ചറുകൾ വേണമെന്ന് മുൻകൂട്ടി വ്യക്തമാക്കണം.'), ('V', 'V', 'ഡിസൈനറോട് ചോദിച്ച് ആവശ്യങ്ങൾ കൃത്യമായി പറയുക.'), ('A', 'wide', 'കാര്യങ്ങൾ നേരത്തെ ചോദിച്ച് മനസ്സിലാക്കാം.')],
 'ആവശ്യങ്ങൾ ആദ്യം\nവ്യക്തമാക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ഡിസൈൻ മാറ്റാനുള്ള സമയം നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് മാറും. നിർമ്മാണം തുടങ്ങുന്നതിന് മുൻപ് ഏതൊക്കെ ഫീച്ചറുകൾ വേണമെന്ന് കൃത്യമായി ചോദിക്കുക. നിങ്ങളുടെ വെബ്സൈറ്റിൽ എന്തൊക്കെ മാറ്റങ്ങളാണ് വേണ്ടത്?',
 cap_en='Website redesign timelines vary depending on features and scope. Always define what you need and ask your designer before starting. What features do you plan to update?',
 cap_mg='Website design maattanaulla samayam ningalude aavashyangalkkanusaritham maarum. Nirmaanam thudangunnathinu munpu ethokke featurukal veenamennu krithyamaayi chodikkuka. Ningalude website-il enthokke maattangalaanu veendathu?')

