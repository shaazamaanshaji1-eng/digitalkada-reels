# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd047', 'restaurant', 'A', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് ഐറ്റം\nകൂടുതൽ വിൽക്കുന്നു എന്നറിയാമോ?', [('A', 'wide', 'റോഷാ, എന്റെ കഫേയിൽ വൈകുന്നേരങ്ങളിൽ ഏത് ഫുഡ് ആണ് കൂടുതൽ വിൽക്കുന്നത് എന്ന് അറിയണം.'), ('V', 'V', 'ആൽവിനേ, ബില്ലിംഗ് ഡാറ്റ ഒരു ഡാഷ്ബോർഡിലേക്ക് മാറ്റിയാൽ ഓരോ സമയത്തെയും ട്രെൻഡ് മനസ്സിലാക്കാം.'), ('A', 'A', 'അത് സ്റ്റോക്ക് മാനേജ്മെന്റിനെ സഹായിക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഡിമാൻഡ് ഉള്ള ഐറ്റങ്ങൾ നേരത്തെ തിരിച്ചറിഞ്ഞ് വേസ്റ്റേജ് കുറയ്ക്കാൻ സാധിക്കും.'), ('V', 'V', 'ഏത് ദിവസമാണ് കൂടുതൽ കസ്റ്റമേഴ്സ് വരുന്നത് എന്ന് നോക്കി സ്റ്റാഫിനെ ക്രമീകരിക്കാം.'), ('A', 'wide', 'ഇത് ബിസിനസ് ലാഭകരമാക്കാൻ നല്ലൊരു വഴിയാണല്ലോ.')],
 'ഭക്ഷണശാലകളിലെ നഷ്ടം ഒഴിവാക്കാൻ\nഡാറ്റ നോക്കി തുടങ്ങാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='റസ്റ്റോറന്റ് ബിസിനസിൽ ലാഭം കൂട്ടാൻ ഏത് വിഭവം കൂടുതൽ വിൽക്കുന്നു എന്ന് കൃത്യമായി അറിയണം. ഡാഷ്ബോർഡുകൾ ഇതിന് നിങ്ങളെ സഹായിക്കും. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en="Boost your restaurant's profit by tracking best-selling items. A data dashboard helps you reduce wastage and plan better. What is your opinion?",
 cap_mg='Restaurant business-il laabham koottan ethu vibhavam kooduthal vilkkunnu ennu krithyamayi ariyanam. Dashboards ithinu ningale sahayikkum. Ningalude abhiprayam enthanu?')

duo('dbd048', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീമിന്റെ പ്രകടനം\nഎങ്ങനെ കൃത്യമായി വിലയിരുത്താം?', [('A', 'wide', 'രാഹുലേ, എന്റെ സെയിൽസ് ടീം ഓരോ മാസവും എത്ര ടാർഗെറ്റ് അച്ചീവ് ചെയ്യുന്നു എന്ന് പെട്ടെന്ന് അറിയണം.'), ('V', 'V', 'നേഹേ, ഓരോ സ്റ്റാഫിന്റെയും സെയിൽസ് ഡാറ്റ ഗ്രാഫ് ആയി കാണിക്കുന്ന ഡാഷ്ബോർഡ് ഇതിന് നല്ലതാണ്.'), ('A', 'A', 'എനിക്ക് ഇത് എവിടെയിരുന്നും നോക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ലൈവ് ഡാറ്റ ആയതുകൊണ്ട് മാസാവസാനം വരെ റിപ്പോർട്ടിനായി കാത്തിരിക്കേണ്ടതില്ല.'), ('V', 'V', 'ആരാണ് മികച്ച രീതിയിൽ വർക്ക് ചെയ്യുന്നത് എന്ന് നോക്കി അവർക്ക് പ്രോത്സാഹനം നൽകാം.'), ('A', 'wide', 'ഇത് ടീമിന്റെ മൊത്തത്തിലുള്ള ആവേശം കൂട്ടാൻ സഹായിക്കും.')],
 'ടീമിന്റെ വളർച്ച അറിയാൻ\nലൈവ് ഡാറ്റ ഉപയോഗിക്കൂ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിനെ കൃത്യമായി നയിക്കാൻ ലൈവ് ഡാറ്റ അത്യാവശ്യമാണ്. ഡാഷ്ബോർഡുകൾ വഴി ഓരോരുത്തരുടെയും പ്രകടനം എളുപ്പത്തിൽ വിലയിരുത്താം. നിങ്ങളുടെ ടീമിന് ഇത് വേണോ?',
 cap_en='Lead your sales team better with live data. Dashboards help you evaluate individual performance in real-time. Does your team need this?',
 cap_mg='Sales team-ine krithyamayi nayikkan live data athyavashyamanu. Dashboards vazhi ororitharudeyum prakadanam eluppathil vilayirutham. Ningalude team-inu ithu veno?')

duo('dbd049', 'owner_abroad', 'A', 'teashop', 'നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന\nപ്രവാസികൾ ഇതൊന്ന് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, ഞാൻ ഗൾഫിലാണ്, നാട്ടിൽ ഒരു പുതിയ ഷോപ്പ് തുടങ്ങുമ്പോൾ എന്തൊക്കെ ഡിജിറ്റൽ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, ഷോപ്പിലെ കാര്യങ്ങൾ അവിടെ പോകാതെ തന്നെ അറിയാൻ ഒരു ക്ലൗഡ് ഡാഷ്ബോർഡ് സെറ്റ് ചെയ്യണം.'), ('A', 'A', 'അതുകൊണ്ട് എനിക്ക് എന്താണ് ഗുണം?'), ('V', 'wide', 'കടയിൽ ഇല്ലാത്ത സമയത്തും സെയിൽസും ക്യാഷ് ബാലൻസും നിങ്ങൾക്ക് ഫോണിൽ കാണാം.'), ('V', 'V', 'വിശ്വസ്തതയോടെ ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാൻ ഇത്തരം സംവിധാനങ്ങൾ സഹായിക്കും.'), ('A', 'wide', 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന എന്റെ ഒരു സുഹൃത്തിനും ഇത് ഉപകാരപ്പെടും.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='പ്രവാസികൾ നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ സുതാര്യത ഉറപ്പാക്കാൻ ഡാഷ്ബോർഡുകൾ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ് എവിടെയിരുന്നും നിയന്ത്രിക്കാം. നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Expats starting businesses in Kerala can ensure transparency with digital dashboards. Monitor everything from abroad. Send this to a friend starting a shop.',
 cap_mg='Pravasikal naattil business thudangumpol sutharyatha urappakkan dashboards sahayikkum. Ningalude business evide irunnum niyanthrikkam. Naattil business thudangunna suhruthinu ithu ayachu kodukkoo.')

duo('dbd050', 'trader', 'B', 'shop', 'സ്റ്റോക്ക് കുറയുന്നത് മുൻകൂട്ടി\nഅറിയാൻ മാർഗമുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, പലപ്പോഴും സാധനങ്ങൾ തീർന്നു പോകുമ്പോഴാണ് ഞാൻ അറിയുന്നത്, ഇത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'ബിനൂ, ലോ സ്റ്റോക്ക് അലേർട്ടുകൾ ഉള്ള ഒരു ഡാഷ്ബോർഡ് ഉണ്ടെങ്കിൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.'), ('A', 'A', 'ഏതൊക്കെ ഐറ്റംസ് ആണ് വേഗത്തിൽ വിറ്റു പോകുന്നത് എന്ന് അതിൽ കാണിക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഇൻവെന്ററി ലെവൽ കുറയുമ്പോൾ സിസ്റ്റം തന്നെ നിങ്ങൾക്ക് സൂചന നൽകും.'), ('V', 'V', 'ഇത് വഴി ആവശ്യമുള്ള സാധനങ്ങൾ കൃത്യസമയത്ത് ഓർഡർ ചെയ്യാൻ സാധിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ സ്റ്റോക്ക് തീർന്ന് കസ്റ്റമേഴ്സ് മടങ്ങിപ്പോകില്ല.')],
 'ഇൻവെന്ററി മാനേജ്മെന്റ് ഇനി\nഡാഷ്ബോർഡ് വഴി എളുപ്പമാക്കാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='സ്റ്റോക്ക് തീരുന്നത് അറിയാൻ വൈകുന്നത് ബിസിനസിന് നഷ്ടമാണ്. ഇൻവെന്ററി ഡാഷ്ബോർഡുകൾ വഴി സ്റ്റോക്ക് നില എപ്പോഴും നിരീക്ഷിക്കാം. നിങ്ങൾ എങ്ങനെയാണ് സ്റ്റോക്ക് നോക്കുന്നത്?',
 cap_en="Don't lose customers due to out-of-stock items. Inventory dashboards help you track stock levels in real-time. How do you track your stock?",
 cap_mg='Stock theerunnathu ariyan vaikunnathu business-inu nashtamanu. Inventory dashboards vazhi stock nila eppozhum nireekshikkam. Ningal enganeyanu stock nokkunnathu?')

