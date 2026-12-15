# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd054', 'sales_team', 'B', 'office', 'സെയിൽസ് ടീമിലെ ഓരോരുത്തരും\nഎത്ര ലീഡ്സ് കൈകാര്യം ചെയ്യുന്നു?', [('A', 'wide', 'രാഹുലേ, ടീമിലെ ഓരോരുത്തരും എത്ര കസ്റ്റമേഴ്സിനെ വിളിക്കുന്നുണ്ടെന്ന് അറിയാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'നേഹേ, സിആർഎം സിസ്റ്റം ഉണ്ടെങ്കിൽ എല്ലാ വിവരങ്ങളും ഒരിടത്ത് കാണാൻ സാധിക്കും.'), ('A', 'A', 'അപ്പോൾ ഓരോരുത്തരുടെയും പെർഫോമൻസ് നമുക്ക് മനസ്സിലാക്കാം അല്ലെ?'), ('V', 'wide', 'അതെ, ആർക്കൊക്കെയാണ് പുതിയ ലീഡുകൾ നൽകിയതെന്നും അവരുടെ സ്റ്റാറ്റസും അറിയാം.'), ('V', 'V', 'ഡാറ്റാ എൻട്രി കുറയ്ക്കാനും ടീമിന് ഇത് കൂടുതൽ സമയം നൽകും.'), ('A', 'wide', 'റിപ്പോർട്ടുകൾ നോക്കി കൃത്യമായ തീരുമാനങ്ങൾ എടുക്കാൻ ഇത് സഹായിക്കും.')],
 'ടീം വർക്ക്\nകൂടുതൽ എളുപ്പമാക്കാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീമിന് വരുന്ന ലീഡുകൾ ഒരിടത്ത് മാനേജ് ചെയ്യാൻ ഒരു സിസ്റ്റം ഉണ്ടോ? ഓരോരുത്തരുടെയും പുരോഗതി വിലയിരുത്താൻ ഇത് സഹായിക്കുന്നു. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ വായിക്കുക.',
 cap_en="Do you have a system to manage leads for your sales team in one place? It helps in evaluating everyone's progress. Read below for more details.",
 cap_mg='Ningalude sales team-inu varunna leads oridathu manage cheyyan oru system undo? Orukkuthrudeyum purogathi vilayiruthan ithu sahayikkunnu. Kooduthal vivarangalkku thazhe vayikkuka.')

duo('crd055', 'real_estate', 'A', 'home', 'പ്രോപ്പർട്ടി എൻക്വയറികൾ പലയിടത്തായി\nചിതറിക്കിടക്കുകയാണോ?', [('A', 'wide', 'അരുണേ, ഫേസ്ബുക്കിലും വാട്സാപ്പിലും വരുന്ന എൻക്വയറികൾ നോക്കാൻ നല്ല ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ പ്ലാറ്റ്\u200cഫോമുകളിൽ നിന്നുള്ള ലീഡുകളും ഒരു സിസ്റ്റത്തിലേക്ക് മാറ്റാവുന്നതാണ്.'), ('A', 'A', 'അപ്പോൾ ഓരോ പ്രോപ്പർട്ടിക്കും എത്ര പേർ താല്പര്യം കാണിച്ചു എന്ന് അറിയാമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ എൻക്വയറിയും ഏത് പ്രോപ്പർട്ടിക്ക് വേണ്ടിയാണെന്ന് തരംതിരിക്കാം.'), ('V', 'V', 'ഇത് പഴയ എൻക്വയറികൾ വീണ്ടും പരിശോധിക്കാനും നമ്മളെ സഹായിക്കും.'), ('A', 'wide', 'എല്ലാ ഡാറ്റയും സുരക്ഷിതമായി ഒരിടത്ത് ഇരിക്കുന്നത് വലിയ ആശ്വാസമാണ്.')],
 'ഡാറ്റ സുരക്ഷിതം\nബിസിനസ് എളുപ്പം', topics.CTAS['crm'][0], theme='new',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് ബിസിനസ്സിൽ വരുന്ന എൻക്വയറികൾ പലയിടത്തായി പോകുന്നുണ്ടോ? എല്ലാ ലീഡുകളും ഒരിടത്ത് സിസ്റ്റമാറ്റിക് ആയി വെക്കുന്നത് ബിസിനസ് എളുപ്പമാക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയൂ.',
 cap_en='Are your real estate enquiries scattered in different places? Keeping all leads systematically in one place makes business easier. Learn more about it.',
 cap_mg='Real estate business-il varunna enquiries palayidathayi pokunundo? Ella leads-um oridathu systematic aayi vekkunnathu business eluppamakkum. Ithinekkurichu kooduthal ariyu.')

duo('crd056', 'education_agent', 'A', 'classroom', 'വിദ്യാർത്ഥികളുടെ അപേക്ഷകളുടെ\nനിലവിലെ അവസ്ഥ അറിയണോ?', [('A', 'wide', 'ആദർശേ, ഓരോ സ്റ്റുഡന്റിന്റെയും ആപ്ലിക്കേഷൻ ഏത് ഘട്ടത്തിലാണെന്ന് അറിയാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നിമ്മീ, ഒരു കസ്റ്റമർ മാനേജ്\u200cമെന്റ് സിസ്റ്റം വഴി ഇത് ലളിതമായി ട്രാക്ക് ചെയ്യാം.'), ('A', 'A', 'അഡ്മിഷൻ കിട്ടിയവരും കിട്ടാത്തവരും ഇതിൽ വെവ്വേറെ കാണിക്കുമോ?'), ('V', 'wide', 'അതെ, ഓരോ സ്റ്റേജും നമുക്ക് ഇതിൽ കസ്റ്റം ആയി സെറ്റ് ചെയ്യാൻ സാധിക്കും.'), ('V', 'V', 'ആവശ്യമായ രേഖകൾ അപ്\u200cലോഡ് ചെയ്യാനും നോട്ട്സ് എഴുതാനും ഇതിൽ സൗകര്യമുണ്ട്.'), ('A', 'wide', 'ഇനി മുതൽ ഏത് സ്റ്റുഡന്റ് വിളിച്ചാലും കൃത്യമായ മറുപടി ഉടൻ നൽകാം.')],
 'കൃത്യമായ വിവരങ്ങൾ\nവിശ്വാസ്യത കൂട്ടുന്നു', topics.CTAS['crm'][0], theme='crm',
 cap_ml='എഡ്യൂക്കേഷൻ ഏജൻസികൾക്ക് ഓരോ വിദ്യാർത്ഥിയുടെയും ആപ്ലിക്കേഷൻ സ്റ്റാറ്റസ് അറിയാൻ ഒരു സിസ്റ്റം അത്യാവശ്യമാണ്. ഇത് നിങ്ങളുടെ പ്രവർത്തനങ്ങൾ കൂടുതൽ സുതാര്യമാക്കും. കൂടുതൽ അറിയാൻ വായിക്കൂ.',
 cap_en='A system is essential for education agencies to know the application status of each student. This will make your operations more transparent. Read to know more.',
 cap_mg='Education agencies-inu oro vidyarthiyudeyum application status ariyan oru system athyavashyamannu. Ithu ningalude pravarthanangal kooduthal sutharyamakkum. Kooduthal ariyan vayikku.')

duo('crd057', 'trader', 'B', 'shop', 'പഴയ കസ്റ്റമേഴ്സിനെ വീണ്ടും\nബന്ധപ്പെടാൻ ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'സുരേഷേ, കുറെ വർഷങ്ങളായി സാധനം വാങ്ങുന്നവരുടെ വിവരങ്ങൾ എന്റെ കയ്യിലില്ല.'), ('V', 'V', 'ബിനൂ, നമ്മുടെ കയ്യിലുള്ള കസ്റ്റമർ ലിസ്റ്റ് കൃത്യമായി സൂക്ഷിച്ചാൽ ഇത് സാധ്യമാണ്.'), ('A', 'A', 'പുതിയ സ്റ്റോക്ക് വരുമ്പോൾ ഇവർക്ക് വിവരം നൽകാൻ കഴിയുമോ?'), ('V', 'wide', 'സിആർഎം ഉപയോഗിച്ച് പഴയ കസ്റ്റമേഴ്സിനെ ഫിൽട്ടർ ചെയ്ത് കണ്ടെത്താം.'), ('V', 'V', 'അവർക്ക് ആവശ്യമുള്ള സാധനങ്ങൾ മുൻകൂട്ടി അറിയിക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'പഴയ കസ്റ്റമേഴ്സിനെ നിലനിർത്താൻ ഇത് വലിയ സഹായമാകും.')],
 'കസ്റ്റമർ ലിസ്റ്റ്\nനിങ്ങളുടെ സമ്പാദ്യം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിൽ പഴയ കസ്റ്റമേഴ്സിനെ വീണ്ടും ബന്ധപ്പെടാൻ സാധിക്കുന്നുണ്ടോ? ഒരു കസ്റ്റമർ ഡാറ്റാബേസ് ഉണ്ടെങ്കിൽ ഇത് വളരെ എളുപ്പമാണ്. ഇതിന്റെ ഗുണങ്ങൾ മനസ്സിലാക്കൂ.',
 cap_en="Are you able to re-engage old customers in your business? It's very easy if you have a customer database. Understand the benefits of this.",
 cap_mg='Ningalude business-il pazhaya customers-ne veendum bandhappedan sadhikkunundo? Oru customer database undenkil ithu valare eluppamannu. Ithinte gunangal manassilakku.')

duo('crd058', 'service_business', 'A', 'teashop', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ സുഹൃത്ത് പുതിയൊരു സർവീസ് സെന്റർ തുടങ്ങുകയാണ്, എന്ത് ടിപ്പാണ് നൽകുക?'), ('V', 'V', 'അനൂ, ആദ്യ ദിവസം മുതൽ തന്നെ കസ്റ്റമർ വിവരങ്ങൾ ഒരു സിസ്റ്റത്തിൽ സൂക്ഷിക്കാൻ പറയൂ.'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ ഇത് വേണോ? കുറച്ചു കഴിഞ്ഞു പോരേ?'), ('V', 'wide', 'ആദ്യം മുതൽ ചെയ്താൽ ഒരു കസ്റ്റമറെ പോലും നമുക്ക് നഷ്ടപ്പെടില്ല.'), ('V', 'V', 'ബിസിനസ് വളരുമ്പോൾ ഈ ഡാറ്റ വലിയൊരു മുതൽക്കൂട്ടായി മാറും.'), ('A', 'wide', 'ശരിയാണ്, അവന് ഈ വീഡിയോ ഉടനെ അയച്ചു കൊടുക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് ഏറ്റവും ഉപകാരപ്പെടുന്ന ഒരു അറിവാണിത്. ആദ്യ ദിവസം മുതൽ തന്നെ കസ്റ്റമർ വിവരങ്ങൾ കൃത്യമായി സൂക്ഷിക്കാം. ഈ വീഡിയോ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='This is very useful knowledge for those starting a new business. Customer information can be kept accurately from day one. Send this video to that friend.',
 cap_mg='Puthiya business thudangunnavarkku ettavum upakarappedunna oru arivannithu. Aadhya divasam muthal thanne customer vivarangal krithyamayi sookshikkam. Ee video aa suhruthinu ayachu kodukku.')

duo('crt059', 'sales_team', 'A', 'office', '3 കാര്യം: പുതിയ സിആർഎം\nതിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ ടീമിന് വേണ്ടി ഒരു സിആർഎം നോക്കുന്നുണ്ട്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യമായി നിങ്ങളുടെ ടീമിന് ഉപയോഗിക്കാൻ എളുപ്പമുള്ളതാണോ എന്ന് നോക്കുക.'), ('A', 'A', 'അത് പ്രധാനമാണ്, ബാക്കി രണ്ട് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'രണ്ടാമത്, നിങ്ങളുടെ നിലവിലെ ബിസിനസ് രീതിയുമായി ഇത് യോജിക്കണം.'), ('V', 'V', 'മൂന്നാമത്, ഭാവിയിൽ ബിസിനസ് വളരുമ്പോൾ മാറ്റങ്ങൾ വരുത്താൻ കഴിയണം.'), ('A', 'wide', 'ശരിയാണ്, ഈ കാര്യങ്ങൾ നോക്കി തന്നെ ഞങ്ങൾ തീരുമാനമെടുക്കാം.')],
 'ശരിയായ സിസ്റ്റം\nബിസിനസ് വളർത്തും', topics.CTAS['crm'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിനായി ഒരു സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ചുള്ള സിസ്റ്റം കണ്ടെത്താൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ വായിക്കൂ.',
 cap_en='3 important things to consider when choosing a CRM for your business. This will help you find a system that fits your needs. Read to know more.',
 cap_mg='Ningalude business-inayi oru CRM thiranjedukkumpol shradhikkyenda 3 pradhana karyangal. Ningalude aavashyangalkkanusarichulla system kandethan ithu sahayikkum. Kooduthal ariyan vayikku.')

