# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd060', 'sales_team', 'A', 'office', 'സെയിൽസ് റെക്കോർഡ് ഒരിടത്ത്\nഇല്ലെങ്കിൽ ബിസിനസ് വളരുമോ?', [('A', 'wide', 'രാഹുലേ, ഓരോ സെയിൽസ് ടീം അംഗവും കസ്റ്റമർ വിവരങ്ങൾ ഓരോ ഡയറിയിലും ഫോണിലുമാണ് വെക്കുന്നത്.'), ('V', 'V', 'നേഹേ, അതാണ് പ്രശ്നം. സിആർഎം എന്ന കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം ഉണ്ടെങ്കിൽ എല്ലാം ഒരിടത്ത് വരും.'), ('A', 'A', 'അതുകൊണ്ട് പ്രത്യേകിച്ച് എന്തെങ്കിലും മെച്ചമുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും. ഒരാൾ അവധിയിലായാലും അയാൾ നോക്കിയ കസ്റ്റമറുടെ അവസ്ഥ മറ്റൊരാൾക്ക് അറിയാം.'), ('V', 'V', 'എൻക്വയറി പുതിയതാണോ വിളിച്ചതാണോ അതോ ഉറപ്പിച്ചതാണോ എന്ന് കൃത്യമായി കാണാൻ പറ്റും.'), ('A', 'wide', 'ശരിയാണ്. ഡാറ്റ ചിതറിക്കിടക്കാതെ നോക്കുന്നത് തന്നെയാകും നല്ലത്.')],
 'വിവരങ്ങൾ ഒരിടത്ത്\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിന് ഒരു സിആർഎം സിസ്റ്റം ഉണ്ടെങ്കിൽ എൻക്വയറികൾ ഒന്നും നഷ്ടപ്പെടില്ല. ബിസിനസ് കൂടുതൽ കാര്യക്ഷമമാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ഓഫീസിൽ ഇത് ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='Keep all your sales leads in one place with a CRM. Avoid data loss when staff change and track every enquiry easily. Do you use a system for this?',
 cap_mg='Sales team leads ellaam oridathu vekkan oru CRM system sahayaikkum. Data nashtapedathe business valartham. Ningal ithu upayogikkunnundo?')

duo('crd061', 'real_estate', 'A', 'teashop', 'പ്രോപ്പർട്ടി എൻക്വയറികൾ\nഫോളോ അപ്പ് ചെയ്യാൻ മറന്നോ?', [('A', 'wide', 'വിഷ്ണൂ, കുറേപ്പേർ വിളിക്കുന്നുണ്ട്. പക്ഷേ പലപ്പോഴും തിരിച്ചു വിളിക്കാൻ മറന്നുപോകുന്നു.'), ('V', 'V', 'അനൂ, അതിനാണ് സിആർഎം ഉപയോഗിക്കുന്നത്. അടുത്ത തവണ എപ്പോൾ വിളിക്കണമെന്ന് ഇതിൽ സെറ്റ് ചെയ്യാം.'), ('A', 'A', 'അതിന് ഓരോ തവണയും നോട്ടിഫിക്കേഷൻ വരുമോ?'), ('V', 'wide', 'വരും. ഓരോ പ്രോപ്പർട്ടിയും ആർക്കൊക്കെ ഇഷ്ടപ്പെട്ടു എന്ന നോട്ട്സ് എഴുതി വെക്കുകയും ചെയ്യാം.'), ('V', 'V', 'സ്റ്റാഫ് മാറിയാലും പഴയ എൻക്വയറികൾ ആർക്കും കൈകാര്യം ചെയ്യാൻ പറ്റും എന്നതാണ് ഗുണം.'), ('A', 'wide', 'ഇനി മുതൽ എൻക്വയറികൾ ഒന്നും മറന്നുപോകില്ലല്ലോ.')],
 'ഫോളോ അപ്പുകൾ\nകൃത്യമായി ചെയ്യാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് ബിസിനസിൽ ഓരോ എൻക്വയറിയും വിലപ്പെട്ടതാണ്. ഫോളോ അപ്പുകൾ മറക്കാതിരിക്കാൻ ഒരു സിസ്റ്റം ശീലമാക്കൂ. എൻക്വയറികൾ എങ്ങനെയാണ് ഇപ്പോൾ മാനേജ് ചെയ്യുന്നത്?',
 cap_en='Never miss a property follow-up again. A CRM helps you track every potential buyer and set reminders. How do you manage your enquiries now?',
 cap_mg='Property enquiries follow-up marakkathe irikkan oru system venam. CRM upayogichal ellaam oridathu kaanam. Enquiries enganeya ippo manage cheyyunnath?')

duo('crd063', 'trader', 'A', 'gulfoffice', 'പഴയ കസ്റ്റമേഴ്സിനെ\nതിരിച്ചറിയാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'ആസിഫേ, വർഷങ്ങൾക്ക് മുൻപ് സാധനം വാങ്ങിയവർ വീണ്ടും വിളിക്കുമ്പോൾ ഡീറ്റെയിൽസ് കിട്ടുന്നില്ല.'), ('V', 'V', 'ഷഹാനേ, ഒരു സിആർഎം സിസ്റ്റം ഉണ്ടെങ്കിൽ ഫോൺ നമ്പർ അടിച്ചാൽ അവരുടെ ഹിസ്റ്ററി കാണാം.'), ('A', 'A', 'അവർ മുൻപ് വാങ്ങിയ സാധനങ്ങളും വിലയും ഒക്കെ അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും. കസ്റ്റമർക്ക് നമ്മളോട് കൂടുതൽ വിശ്വാസം തോന്നാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'ഏത് തരം കസ്റ്റമറാണ് കൂടുതൽ ലാഭം തരുന്നത് എന്നും ഇതിലൂടെ കണ്ടെത്താം.'), ('A', 'wide', 'പഴയ വിവരങ്ങൾ തപ്പി സമയം കളയേണ്ടി വരില്ലല്ലോ.')],
 'കസ്റ്റമർ ഹിസ്റ്ററി\nവിരൽത്തുമ്പിൽ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='പഴയ കസ്റ്റമർ വിവരങ്ങൾ പെട്ടെന്ന് കണ്ടെത്തുന്നത് ബിസിനസ്സിൽ വലിയ മാറ്റമുണ്ടാക്കും. ഒരു സിആർഎം വഴി നിങ്ങളുടെ എല്ലാ ഇടപാടുകളും ട്രാക്ക് ചെയ്യാം. പഴയ വിവരങ്ങൾ എങ്ങനെയാണ് ഇപ്പോൾ കണ്ടെത്തുന്നത്?',
 cap_en="Knowing your customer's history builds trust. Use a CRM to access past purchase details instantly and improve sales. How do you find old customer records?",
 cap_mg='Pazhaya customer details thappi samayam kalayenda. Oru CRM undenkil ellaam viral thumbil kittum. Ningal enganeya details thappunnath?')

duo('crd064', 'service_business', 'A', 'cafe', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് ഒരു ടിപ്പ്', [('A', 'wide', 'റോഷാ, സുഹൃത്ത് ഒരു പുതിയ സർവീസ് സെന്റർ തുടങ്ങുകയാണ്. അവന് എന്ത് ഉപദേശമാണ് നൽകുക?'), ('V', 'V', 'ആൽവിനേ, ആദ്യ ദിവസം മുതൽ എല്ലാ എൻക്വയറികളും ഒരു സിആർഎമ്മിൽ രേഖപ്പെടുത്താൻ പറയൂ.'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ അത് വേണോ?'), ('V', 'wide', 'അതെ. ഡാറ്റ ആദ്യമേ കൃത്യമായാൽ പിന്നീട് ബിസിനസ് സ്കെയിൽ ചെയ്യാൻ എളുപ്പമായിരിക്കും.'), ('V', 'V', 'ഏതൊക്കെ പരസ്യങ്ങളിൽ നിന്നാണ് കസ്റ്റമർ വരുന്നത് എന്ന് മനസ്സിലാക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്. ഈ വീഡിയോ അവന് ഇപ്പോൾ തന്നെ അയച്ചു കൊടുക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ തന്നെ ഡാറ്റ മാനേജ്മെന്റ് ശ്രദ്ധിക്കണം. ഒരു സിആർഎം സിസ്റ്റം ബിസിനസ് വളർത്താൻ സഹായിക്കും. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Start your business right with a CRM system. It helps in tracking leads and scaling your operations from day one. Send this to a friend starting a business.',
 cap_mg='Puthiya business thudangumbol thanne CRM shradhikkanam. Data nallonam manage cheyyan ithu sahayaikkum. Puthiya business thudangunna suhruthinu ithu ayachu kodukkoo.')

duo('crt065', 'sales_team', 'B', 'office', '3 കാര്യം:\nസിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സിലേക്ക് ഒരു സിആർഎം വാങ്ങാൻ തീരുമാനിച്ചു. എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം നോക്കേണ്ടത് അത് ഉപയോഗിക്കാൻ എത്രത്തോളം എളുപ്പമാണ് എന്നതാണ്.'), ('A', 'A', 'മൊബൈലിൽ ഉപയോഗിക്കാൻ പറ്റുന്നത് വേണോ?'), ('V', 'wide', 'അതാണ് രണ്ടാമത്തെ കാര്യം. ടീമിന് എവിടെയിരുന്നും വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യാൻ പറ്റണം.'), ('V', 'V', 'മൂന്നാമതായി, ഭാവിയിൽ ബിസിനസ് വളരുമ്പോൾ കൂടുതൽ ഫീച്ചറുകൾ ചേർക്കാൻ പറ്റുമോ എന്ന് നോക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചു തന്നെ ഒരു സിസ്റ്റം കണ്ടെത്താം.')],
 'ശരിയായ സിസ്റ്റം\nബിസിനസ് വളർത്തും', topics.CTAS['crm'][0], theme='tip',
 cap_ml='സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഉപയോഗിക്കാനുള്ള എളുപ്പവും മൊബൈൽ ആക്സസും വളരെ പ്രധാനമാണ്. നിങ്ങളുടെ സിസ്റ്റത്തിൽ ഈ ഫീച്ചറുകൾ ഉണ്ടോ?',
 cap_en='Keep these 3 things in mind when choosing a CRM. Ease of use and mobile accessibility are key for your sales team. Does your CRM have these features?',
 cap_mg='CRM thiranjedukkumbol ee 3 karyam shradhikkoo. Upayogikkanulla eluppam valare pradhanamanu. Ningalude system-il ee features undo?')

