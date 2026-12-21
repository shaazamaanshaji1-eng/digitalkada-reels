# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd195', 'shop_owner', 'A', 'shop', 'കസ്റ്റമർക്ക് ഡിഎം അയക്കാൻ\nസമയപരിധി ഉണ്ടെന്ന് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, എന്റെ ബോട്ടീക്കിലേക്ക് ഇൻസ്റ്റഗ്രാമിൽ വരുന്നവർക്ക് എപ്പോൾ വേണമെങ്കിലും ഡിഎം അയക്കാമോ?'), ('V', 'V', 'ബിനൂ, ഇല്ല, കസ്റ്റമർ സന്ദേശം അയച്ച ശേഷം 24 മണിക്കൂർ വരെ മാത്രമേ ഓട്ടോമാറ്റിക് ഡിഎം അയക്കാൻ പറ്റു.'), ('A', 'A', 'സമയം കഴിഞ്ഞാൽ പിന്നെ മെസ്സേജ് പോകില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഇൻസ്റ്റഗ്രാമിന്റെ നിയമപ്രകാരം ആ വിൻഡോ കഴിഞ്ഞാൽ മെസ്സേജ് അയക്കാൻ പറ്റില്ല.'), ('V', 'V', 'അനാവശ്യ സന്ദേശങ്ങൾ ഒഴിവാക്കാനാണ് ഇൻസ്റ്റഗ്രാം ഈ സമയം വെച്ചിരിക്കുന്നത്.'), ('A', 'wide', 'അപ്പോൾ ആ സമയം കൃത്യമായി ഓർത്ത് മെസ്സേജ് ചെയ്യണം.')],
 'ഡിഎം അയക്കാൻ\n24 മണിക്കൂർ ലിമിറ്റ്', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമാറ്റിക് ഡിഎമ്മുകൾക്ക് 24 മണിക്കൂർ സമയപരിധിയുണ്ട്. ഉപഭോക്താവ് മെസ്സേജ് അയക്കുകയോ കമന്റ് ചെയ്യുകയോ ചെയ്ത ശേഷം മാത്രമാണ് ഈ വിൻഡോ തുറക്കുന്നത്. നിങ്ങളുടെ ബിസിനസ് മെസ്സേജുകൾ കൃത്യസമയത്ത് അയക്കാറുണ്ടോ?',
 cap_en="Instagram allows automated direct messages only within a 24-hour window from the user's last interaction. This protects users from spam and ensures timely responses. Do you reply to inquiries within this timeframe?",
 cap_mg='Instagram automatic DM-ukalkku 24 manikkoor samayaparidhiyundu. Customer message ayacha shesham mathramaanu ee window thurakkunnathu. Ningalude business messages krithya samayath ayakkaarundo?')

duo('igd197', 'clinic', 'B', 'office', 'രാത്രിയിലെ ഡിഎം ഇൻക്വയറികൾക്ക്\nമറുപടി നൽകാൻ വഴി ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ഡെന്റൽ ക്ലിനിക്കിലേക്ക് രാത്രി വരുന്ന ഡിഎമ്മുകൾക്ക് മറുപടി അയക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, മെറ്റാ എപിഐ ഉപയോഗിച്ച് ഓട്ടോമാറ്റിക് റിപ്ലൈ സെറ്റ് ചെയ്താൽ മതി.'), ('A', 'A', 'ക്ലിനിക്ക് അടച്ച ശേഷവും മെസ്സേജ് പോകുമോ?'), ('V', 'wide', 'പോകും, രാത്രി സമയത്തും ഓട്ടോമേഷൻ വഴി അപൊയിന്റ്മെന്റ് വിവരങ്ങൾ കസ്റ്റമർക്ക് കിട്ടും.'), ('V', 'V', 'സമയവും വിവരങ്ങളും കൃത്യമായി കൊടുക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'രാത്രിയിലെ അന്വേഷണങ്ങൾ ഇനി വിട്ടുപോകില്ല.')],
 'രാത്രിയിലും വരും\nഓട്ടോമാറ്റിക് റിപ്ലൈ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='സ്ഥാപനം അടച്ച ശേഷവും വരുന്ന ഇൻസ്റ്റഗ്രാം മെസ്സേജുകൾക്ക് ഒഫീഷ്യൽ ഓട്ടോമേഷൻ വഴി ഉടൻ മറുപടി നൽകാം. അപ്പോയിന്റ്മെന്റ് വിവരങ്ങളും സർവീസ് വിവരങ്ങളും കസ്റ്റമർക്ക് തൽസമയം ലഭിക്കും. നിങ്ങളുടെ ക്ലിനിക്കിൽ ഈ സംവിധാനം ഉണ്ടോ?',
 cap_en='Automate night-time Instagram inquiries using official tools so potential patients get immediate appointment details even outside business hours. Have you set up instant replies for your business?',
 cap_mg='Sthaapanam adacha shesham varunna Instagram message-ukalkku official automation vazhi udan marupadi nalkam. Appointment vivarangal customer-ku thalsamayam labhikkum. Ningalude clinic-il ee samvidhaanam undo?')

duo('igd199', 'service_business', 'A', 'home', 'ഇൻസ്റ്റഗ്രാം പേജിന്റെ അഡ്മിൻ എക്സസ്\nആർക്കൊക്കെ നൽകണം?', [('A', 'wide', 'അരുണേ, എന്റെ സർവീസ് ബിസിനസ് പേജിന്റെ അഡ്മിൻ അക്സസ് ഐഡി മാറ്റാൻ ഡെവലപ്പർ പറയുന്നു.'), ('V', 'V', 'സ്നേഹേ, നിങ്ങളുടെ സ്വന്തം മെയിൽ ഐഡിയിൽ അഡ്മിൻ ആക്\u200cസസ് എപ്പോഴും സൂക്ഷിക്കണം.'), ('A', 'A', 'ഡെവലപ്പർമാർക്ക് സ്വന്തം ഐഡി കൊടുക്കാൻ പാടില്ലേ?'), ('V', 'wide', 'പാടില്ല, ആക്\u200cസസ് പോയാൽ പിന്നീട് പേജ് തിരികെ കിട്ടാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ഒഫീഷ്യൽ ആക്\u200cസസ് എപ്പോഴും ബിസിനസ് ഉടമയുടെ കയ്യിൽ തന്നെ ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'എന്റെ അഡ്മിൻ പെർമിഷൻ ഇനി ആർക്കും വിട്ടുകൊടുക്കില്ല.')],
 'അഡ്മിൻ അക്സസ്\nകയ്യിൽ കരുതൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ബിസിനസ് ഇൻസ്റ്റഗ്രാം പേജുകളുടെയും ഫേസ്ബുക്ക് ബിസിനസ് മാനേജറുടെയും പ്രാഥമിക അഡ്മിൻ ആക്\u200cസസ് എപ്പോഴും ഉടമയുടെ സ്വന്തം മെയിലിൽ തന്നെയായിരിക്കണം. ഏജൻസികൾക്കോ ഡെവലപ്പർമാർക്കോ പാർട്ണർ അക്സസ് മാത്രം നൽകുക. നിങ്ങളുടെ പേജ് സുരക്ഷിതമാണോ?',
 cap_en='Always retain primary admin ownership of your business pages on your personal official email. Provide agency or developer access via standard Meta business permissions. Is your business page access safe?',
 cap_mg='Business Instagram page-ukalude primary admin access eppozhum udamayude swantham mail-il aayirikkanam. Developers-inu partner access mathram nalkuka. Ningalude page surakshithamaano?')

duo('igt200', 'shop_owner', 'A', 'hotellobby', '3 കാര്യം: ഓട്ടോമേഷൻ കൊടുക്കും മുൻപ്', [('A', 'wide', 'ജെയ്സൺ, ഓൺലൈൻ ഷോപ്പിൽ ഡിഎം ഓട്ടോമേഷൻ ചെയ്യും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി പരിശോധിക്കണം.'), ('V', 'V', 'ഒന്ന് ഒഫീഷ്യൽ മെറ്റാ എപിഐ ആണെന്ന് ഉറപ്പാക്കുക, വ്യാജ ബോട്ട് ആപ്പുകൾ ഒഴിവാക്കുക.'), ('V', 'wide', 'രണ്ട് 24 മണിക്കൂർ ഡിഎം വിൻഡോ മനസ്സിലാക്കി മറുപടികൾ പ്ലാൻ ചെയ്യുക.'), ('V', 'V', 'മൂന്ന് പാസ്\u200cവേഡ് ആർക്കും കൊടുക്കാതെ ഫേസ്ബുക്ക് ബിസിനസ് മാനേജർ വഴി മാത്രം അക്സസ് നൽകുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഉറപ്പുവരുത്തി വേണം ഓട്ടോമേഷൻ ചെയ്യാൻ.')],
 'ഓട്ടോമേഷനിൽ മൂന്ന്\nകാര്യം ശ്രദ്ധിക്കൂ', topics.CTAS['insta'][0], theme='tip',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ ഒഫീഷ്യൽ എപിഐ മാത്രം ഉപയോഗിക്കുക, 24 മണിക്കൂർ സമയപരിധി മനസ്സിലാക്കുക, പാസ്\u200cവേഡുകൾ പങ്കുവെക്കാതിരിക്കുക. സുരക്ഷിതമായി ഓട്ടോമേഷൻ സെറ്റ് ചെയ്യാം. നിങ്ങളുടെ കടയിൽ ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='Before setting up Instagram DM automation, check 3 essential things: use official Meta APIs, follow the 24-hour messaging window, and never reveal page passwords. Are you planning DM automation for your online store?',
 cap_mg='Instagram DM automation cheyyumbol official API mathram upayogikkuka, 24 manikkoor samayaparidhi manassilaakkuka, password nalkaathirikkuka. Ningalude kada-yil automation upayogikkunundo?')

