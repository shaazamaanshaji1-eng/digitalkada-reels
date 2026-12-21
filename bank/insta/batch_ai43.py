# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd179', 'clinic', 'B', 'office', 'ഇൻസ്റ്റഗ്രാം ഡിഎം അയക്കാൻ\n24 മണിക്കൂർ ലിമിറ്റോ?', [('A', 'wide', 'രാഹുലേ, പേഷ്യന്റ്സിന് ഇൻസ്റ്റഗ്രാം വഴി എപ്പോൾ വേണമെങ്കിലും തിരിച്ച് മെസ്സേജ് അയക്കാമോ?'), ('V', 'V', 'നേഹേ, അവർ ആദ്യം മെസ്സേജ് അയച്ചാൽ 24 മണിക്കൂർ വരെ മാത്രമേ തിരിച്ച് അയക്കാൻ പറ്റൂ.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ഈ 24 മണിക്കൂർ പരിധി?'), ('V', 'wide', 'സ്പാം സന്ദേശങ്ങൾ തടയാൻ മെറ്റ വച്ച ഔദ്യോഗിക നിയമമാണിത്.'), ('V', 'V', 'ഉപഭോക്താവ് ചോദിക്കുമ്പോൾ മാത്രം വിവരങ്ങൾ നൽകാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഈ സമയപരിധി ഓർത്ത് ഇനി സന്ദേശങ്ങൾ അയക്കാം.')],
 'സന്ദേശങ്ങൾക്ക് കൃത്യമായി\nമറുപടി നൽകൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം വഴി ഉപഭോക്താക്കൾക്ക് തിരിച്ച് സന്ദേശം അയക്കുമ്പോൾ 24 മണിക്കൂർ പരിധി ശ്രദ്ധിക്കുക. സ്പാം തടയാൻ മെറ്റ നൽകുന്ന ഔദ്യോഗിക നയമാണിത്. നിങ്ങളുടെ ക്ലിനിക്ക് അക്കൗണ്ടിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Be aware of the 24-hour limit when replying to Instagram DMs. This Meta policy prevents spam and ensures clear communication. Are you following this for your clinic page?',
 cap_mg='Instagram DM vazhi reply kodukkumbol 24 hour limit ariyaamo? Spam thadayaan Meta konduvanna rule aaanithu. Ningaludeya page-il ithu dhyanikaarundo?')

duo('igd183', 'shop_owner', 'A', 'gulfoffice', 'സുഹൃത്ത് ബിസിനസ്സ് തുടങ്ങുകയാണോ?\nഈ കാര്യം പറയൂ', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇൻസ്റ്റഗ്രാമിൽ എന്ത് നിർദ്ദേശം നൽകണം?'), ('V', 'V', 'ഷഹാനേ, വ്യാജ ബോട്ടുകൾ ഒഴിവാക്കി ഔദ്യോഗിക ഓട്ടോമേഷൻ മാത്രം ഉപയോഗിക്കാൻ പറയണം.'), ('A', 'A', 'വ്യാജ ബോട്ടുകൾ ഉപയോഗിച്ചാൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'അക്കൗണ്ട് പൂട്ടിപ്പോകാൻ വ്യാജ സോഫ്റ്റ്\u200cവെയറുകൾ കാരണമാകും.'), ('V', 'V', 'ഔദ്യോഗിക എപിഐ വഴിയുള്ള ഡിഎം സംവിധാനം അക്കൗണ്ടിനെ സുരക്ഷിതമാക്കും.'), ('A', 'wide', 'ഈ വിവരം ഞാൻ അവന് അയച്ചുകൊടുക്കാം.')],
 'പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തുക്കൾ ഇൻസ്റ്റഗ്രാം പേജ് ചെയ്യുമ്പോൾ വ്യാജ ബോട്ടുകൾ ഉപയോഗിച്ച് അക്കൗണ്ട് നഷ്ടപ്പെടുത്തരുത്. ഔദ്യോഗിക എപിഐ സംവിധാനങ്ങൾ മാത്രം ഉപയോഗിക്കാൻ ശ്രദ്ധിക്കുക. പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ.',
 cap_en='Friends starting a new business should avoid fake follow/reply bots to protect their Instagram page. Official API is the safest way to automate. Send this to a friend starting a shop!',
 cap_mg='Puthiya kadakal thudangunna koottukaarkku ithu ariyatha kondu account block aavaam. Fake bots ozhivaki official API maathram use cheyyaan parayoo. Puthiya business thudangunna koottukaaranu ithu ayachooh?')

duo('igt184', 'service_business', 'B', 'teashop', '3 കാര്യം:\nഓഫീഷ്യൽ എപിഐ അറിയാൻ', [('A', 'wide', 'വിഷ്ണൂ, ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ഒന്നാമതായി വ്യാജ ബോട്ടുകൾ പൂർണ്ണമായി ഒഴിവാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ പ്രധാന കാര്യം എന്താണ്?'), ('V', 'wide', '24 മണിക്കൂർ ലിമിറ്റ് മനസ്സിലാക്കി സന്ദേശങ്ങൾ അയക്കുക.'), ('V', 'V', 'മൂന്നാമതായി മെറ്റയുടെ ഔദ്യോഗിക എപിഐ വഴി മാത്രം സിസ്റ്റം ചെയ്യുക.'), ('A', 'wide', 'കാര്യങ്ങൾ മനസ്സിലായി.')],
 'നിയമപരമായി മാത്രം\nഓട്ടോമേഷൻ ഉപയോഗിക്കൂ', topics.CTAS['insta'][0], theme='tip',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം ഓട്ടോമേഷൻ സ്ഥാപനത്തിൽ നടപ്പിലാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന നിയമങ്ങൾ ഇതാ. വ്യാജ ബോട്ടുകൾ ഒഴിവാക്കി സുരക്ഷിതമായി ഓട്ടോമേഷൻ സെറ്റ് ചെയ്യൂ. നിങ്ങളുടെ പേജിൽ ഇത് ചെയ്തു കഴിഞ്ഞോ?',
 cap_en='3 essential facts to keep in mind before setting up Instagram DM automation. Protect your brand using official Meta API rules. Have you set up automation for your business?',
 cap_mg='Instagram DM automation set cheyyum munpu ariyeenda 3 karyangal ithaa. Page secure aayi automate cheyyaan official API maathram upayogikkoo. Ningalude page-il ithu cheithitto?')

