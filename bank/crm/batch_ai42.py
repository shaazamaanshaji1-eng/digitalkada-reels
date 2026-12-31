# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd181', 'service_business', 'B', 'office', 'ഫോൺ നമ്പർ മാത്രം വെച്ചാൽ\nഫോളോ അപ്പ് നടക്കുമോ?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ വിളിച്ച് എൻക്വയറി പറഞ്ഞിരുന്നു. പക്ഷേ പിന്നീട് വിളിക്കാൻ മറന്നു.'), ('V', 'V', 'നേഹേ, കസ്റ്റമർ ലിസ്റ്റ് സിആർഎം സിസ്റ്റത്തിൽ സൂക്ഷിച്ചാൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.'), ('A', 'A', 'നോട്ട്പാഡിലോ ഫോണിലോ കുറിച്ചാൽ പോരേ?'), ('V', 'wide', 'അങ്ങനെ ചെയ്യുമ്പോൾ എന്നാണ് അടുത്ത ഫോളോ അപ്പ് എന്ന് ഓർമ്മ കാണില്ല.'), ('V', 'V', 'സിആർഎമ്മിൽ കാര്യങ്ങൾ കൃത്യമായി കുറിച്ചാൽ അവസരങ്ങൾ നഷ്ടപ്പെടില്ല.'), ('A', 'wide', 'ഇനി എല്ലാ എൻക്വയറിയും സിആർഎമ്മിൽ കൃത്യമായി നോട്ട് ചെയ്യാം.')],
 'എൻക്വയറികൾ കൃത്യമായി സൂക്ഷിക്കാം\nവളർച്ച നേടാം', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസിൽ ഫോളോ അപ്പുകൾ മറന്നു പോകുന്നത് ഒഴിവാക്കാൻ സിആർഎം സഹായിക്കും. എൻക്വയറികൾ ഒരു സ്ഥലത്ത് ക്രമീകരിക്കാൻ ഇത് ആവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസ്സ് രീതി മാറ്റാൻ തയ്യാറാണോ?',
 cap_en='Keep track of all your service business leads and follow-ups in one place with a CRM. Never miss a customer call again. Ready to streamline your operations?',
 cap_mg='Service business-il follow-up marannu pokunnath thadayaan CRM sahayaikkum. Customer details elam oru sthalathu sookshikkaam. Ningaludey business scalable aakkaano?')

duo('crd182', 'sales_team', 'A', 'teashop', 'സെയിൽസ് ടീം വിവരങ്ങൾ\nഎക്സലിൽ വെച്ചാൽ കുഴപ്പമുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, സെയിൽസ് ടീമിന്റെ ലീഡുകൾ എക്സൽ ഷീറ്റിൽ സൂക്ഷിക്കുന്നത് കുഴപ്പമാണോ?'), ('V', 'V', 'അനൂ, എക്സൽ ഉപയോഗിക്കുമ്പോൾ എല്ലാവരും ഒരേ സമയം മാറ്റങ്ങൾ വരുത്തുന്നത് ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'സിആർഎം വന്നാൽ എന്താണ് വ്യത്യാസം?'), ('V', 'wide', 'ആര് എപ്പോൾ വിളിച്ചു എന്നും അടുത്ത ഫോളോ അപ്പ് എപ്പോഴാണെന്നും വ്യക്തമാകും.'), ('V', 'V', 'ടീം മാറினாலும் വിവരങ്ങൾ ഒന്നും നഷ്ടപ്പെടാതെ ബിസിനസ്സിൽ തുടരും.'), ('A', 'wide', 'എന്നാൽ ടീമിനായി ഉടൻ ഒരു സിആർഎം നോക്കാം.')],
 'എക്സൽ മാറ്റാം\nസിആർഎം ഉപയോഗിക്കാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='സെയിൽസ് ടീമിന്റെ പ്രവർത്തനം കൂടുതൽ വ്യക്തമാക്കാൻ ഒരു സിആർഎം സഹായിക്കും. എക്സൽ ഷീറ്റിലെ ആശയക്കുഴപ്പങ്ങൾ ഇനി വേണ്ട. നിങ്ങളുടെ ടീമിന് സിആർഎം ആവശ്യമില്ലേ?',
 cap_en='Replace manual Excel tracking with a clear CRM for your sales team. Keep all customer interaction history in one shared platform. Is your team ready to scale?',
 cap_mg='Sales team-inte leads Excel-il idumbolulla kuzhappangal CRM vazhi maattaam. Ellam oru sthalathu maathram. Ningalude team-inu CRM vendaey?')

duo('crd183', 'real_estate', 'B', 'cafe', 'പ്രോപ്പർട്ടി കാണാൻ വന്നവർ\nവിളിക്കാൻ മറന്നോ?', [('A', 'wide', 'റോഷാ, കഴിഞ്ഞ ആഴ്ച പ്രോപ്പർട്ടി കണ്ടവർക്ക് വീണ്ടും ഫോൺ ചെയ്യാൻ പറ്റിയില്ല.'), ('V', 'V', 'ആൽവിനേ, റീയൽ എസ്റ്റേറ്റ് ബിസിനസിൽ ഓരോ കസ്റ്റമറുടെയും വിവരങ്ങൾ സിആർഎമ്മിൽ ഇടണം.'), ('A', 'A', 'ഡയറിയിൽ എഴുതി വെച്ചാൽ പോരേ?'), ('V', 'wide', 'ഡയറിയിൽ തിരയുമ്പോൾ സമയം പോകും, വിവരങ്ങൾ കൃത്യമായി കിട്ടില്ല.'), ('V', 'V', 'സിആർഎമ്മിൽ അതാത് ദിവസത്തെ ഫോളോ അപ്പ് ഓർമ്മപ്പെടുത്തലുകൾ വരും.'), ('A', 'wide', 'എന്നാൽ എല്ലാ പ്രോപ്പർട്ടി ലീഡുകളും സിആർഎമ്മിലേക്ക് മാറ്റാം.')],
 'ലീഡുകൾ കളയാതിരിക്കൂ\nസിആർഎം തുടങ്ങൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് ബിസിനസിൽ ഓരോ കസ്റ്റമർ ഫോളോ അപ്പും പ്രധാനമാണ്. സിആർഎം ഉപയോഗിച്ച് എല്ലാ വിവരങ്ങളും സൂക്ഷിക്കൂ. ഇന്ന് തന്നെ മാറ്റങ്ങൾ വരുത്തേണ്ടേ?',
 cap_en='Never miss a property enquiry or follow-up call. Organize all real estate leads efficiently with a proper CRM. Want to optimize your property sales?',
 cap_mg='Real estate business-il enquiry vannittu follow-up marannu poya kalangal maattaam. CRM vazhi ellaam oru sthalathu aakkaam. Ningalude business maattendaey?')

duo('crd185', 'trader', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്സ് വിവരങ്ങൾ\nഗൾഫിലിരുന്ന് കാണാമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സിലെ ലീഡുകൾ കാണാൻ സാധിക്കുമോ?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ സിആർഎം ഉണ്ടെങ്കിൽ എവിടെയിരുന്നും വിവരങ്ങൾ കാണാൻ സാധിക്കും.'), ('A', 'A', 'സ്റ്റാഫ് കാര്യങ്ങൾ അപ്ഡേറ്റ് ചെയ്യുന്നുണ്ടോ എന്ന് അറിയുമോ?'), ('V', 'wide', 'ഓരോ സ്റ്റാഫും എന്ന് വിളിച്ചു എന്ന് സിആർഎമ്മിൽ കാണാം.'), ('V', 'V', 'ഇത് ബിസിനസ്സ് പ്രവർത്തനം കൂടുതൽ സുതാര്യമാക്കും.'), ('A', 'wide', 'നാട്ടിൽ ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'ഗൾഫിലിരുന്ന് ബിസിനസ്സ് ചെയ്യാൻ\nഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സ് കാര്യങ്ങൾ ട്രാക്ക് ചെയ്യാൻ സിആർഎം സഹായിക്കും. സ്റ്റാഫിന്റെ പ്രവർത്തനങ്ങൾ കൃത്യമായി അറിയാം. നാട്ടിൽ ബിസിനസ്സ് ഉള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Monitor your business leads and team activities in Kerala from anywhere in the Gulf using a CRM. Share this video with a friend running a business back home.',
 cap_mg='Gulfil irunnu naattile business leads track cheyyaan CRM thudango. Business thudangiya suhruthinu ee video ayachu kodukkoo.')

