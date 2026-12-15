# insta: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd037', 'shop_owner', 'A', 'shop', 'കമ്മന്റ് ചെയ്തവർക്ക് ഡിഎം വരുന്നത്?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർ കമ്മന്റ് ചെയ്തോട് ഡിഎം മാത്രം വരാൻ ഏതു വഴി?'), ('V', 'V', 'ബിനൂ, ഔദ്യോഗിക API ഉപയോഗിച്ച് കീവേഡ് കമ്മന്റ് ചെയ്താൽ ഡിഎം വരും.'), ('A', 'A', 'അതാണോ സുരക്ഷിതമായ മാർഗ്ഗം?'), ('V', 'wide', 'അതെ. ഫേക്ക് ബോട്ടുകൾ അക്കൗന്റ് ബ്ലോക്ക് ചെയ്യാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'മറ്റുള്ളവർ പ്രതികരിച്ച ശേഷം 24 മണിക്കൂർ മാത്രം ഇത് സാധ്യം.'), ('A', 'wide', 'എന്റെ സാധനങ്ങൾക്കായി ഇത് ഉപയോഗിക്കാം.')],
 'കീവേഡ് കമ്മന്റ്, \nഡിഎം ലഭിക്കും.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റാഗ്രാമിൽ കസ്റ്റമർ കമ്മന്റ് ചെയ്യുമ്പോൾ ഓട്ടോമേറ്റഡ് ഡിഎം വരാൻ ഔദ്യോഗിക API ഉപയോഗിക്കാം. ഫേക്ക് ബോട്ടുകൾ അക്കൗന്റിന് കേടുപാടുകൾ വരുത്താം. നിങ്ങളുടെ ബിസിനസിന് ഡിഎം മാനേജ്മെന്റ് എങ്ങനെയാണ്?',
 cap_en="Use Instagram's official API for automated DMs when customers comment. Fake bots risk your account. How do you manage DMs for your business?",
 cap_mg='Instagram-od official API use cheythu customer comment cheythal DM varundachu. Fake bots account-ku kaduppattu verundhu. Neeng business-ku DM manage cheyyundu enthanu?')

duo('igd038', 'clinic', 'B', 'cafe', 'രാത്രി വന്ന ഡിഎംസ് എങ്ങനെ?', [('A', 'wide', 'റോഷാ, രാത്രി വന്നവർക്ക് ഡോക്ടർ ഇല്ല, എനിക്കെന്ത് ചെയ്യണം?'), ('V', 'V', 'ആൽവിനേ, ഔദ്യോഗിക ഓട്ടോമേഷൻ വഴി പ്രിവ്യൂ ഡിഎം അയക്കാം.'), ('A', 'A', 'അത് എപ്പോൾ വരെ പ്രവർത്തിക്കും?'), ('V', 'wide', 'ഉദ്ദേശം 24 മണിക്കൂറാണ് അവസാന സമയം.'), ('V', 'V', 'അതിനു മുമ്പ് സന്ദർശന സമയം വ്യക്തമാക്കണം.'), ('A', 'wide', 'ഇനി രാത്രി വന്നവർക്ക് സഹായം ചെയ്യാം.')],
 'ഓട്ടോ റിപ്ലൈ, \nസമയം കാണിക്കും.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ക്ലിനിക്കിൽ രാത്രി വന്നവർക്ക് ഡോക്ടർ ഇല്ലെങ്കിൽ ഔദ്യോഗിക ഓട്ടോമേഷൻ ഉപയോഗിച്ച് പ്രിവ്യൂ ഡിഎം അയക്കാം. 24 മണിക്കൂർ ലിമിറ്റ് ശ്രദ്ധിക്കണം. നിങ്ങളുടെ ക്ലിനിക്ക് എങ്ങനെയാണ് രാത്രി ഡിഎംസ് മാനേജ് ചെയ്യുന്നത്?',
 cap_en='For clinics, use official automation to send preview DMs at night. Note the 24-hour limit. How does your clinic manage night DMs?',
 cap_mg='Clinic-il raatri vannavarkku doctor illangil official automation use cheythu preview DM ayakkam. 24-hour limit shridhikkunu. Neeng clinic enthanu raatri DMs manage cheyyundu?')

duo('igd042', 'shop_owner', 'A', 'home', 'നിങ്ങളുടെ സഹോദരൻ ഷോപ്പ് തുടങ്ങുന്നു.', [('A', 'wide', 'അരുണേ, എന്റെ സഹോദരൻ ഷോപ്പ് തുടങ്ങുന്നു, ഏത് ഡിഎം ട്രിക്ക്?'), ('V', 'V', 'സ്നേഹേ, കീവേഡ് കമ്മന്റ് ചെയ്താൽ ഡിഎം വരുന്ന ഔദ്യോഗിക API.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'കസ്റ്റമർ കമ്മന്റ് ചെയ്യുമ്പോൾ തൊട്ടുപിന്നാലെ ഡിഎം വരും.'), ('V', 'V', 'അക്കൗണ്ട് സുരക്ഷിതമായി നിലനിർത്താനും സമയം ലാഭിക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'എന്റെ സഹോദരന് ഇത് അയയ്ക്കണം.')],
 'സഹോദരന് അയയ്ക്കൂ, \nഷോപ്പ് സുഗമം.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഷോപ്പ് തുടങ്ങുന്ന സഹോദരന് കീവേഡ് കമ്മന്റ് ഡിഎം ട്രിക്ക് അറിയിക്കണം. ഇൻസ്റ്റാഗ്രാം ഔദ്യോഗിക API ഉപയോഗിക്കുന്നത് അക്കൗണ്ട് സുരക്ഷിതമാക്കും. നിങ്ങളുടെ സഹോദരന് ഇത് അറിയാമോ?',
 cap_en='Tell your brother starting a shop about the keyword comment DM trick. Using official Instagram API keeps the account safe. Does your brother know this?',
 cap_mg='Shop thanngunna sahodarankku keyword comment DM trick arichu. Instagram official API use cheyyundu account safe ayikkum. Neengude sahodarankku idhu arichu?')

duo('igt043', 'clinic', 'B', 'office', '3 കാര്യം: ഡിഎം ഓട്ടോമേറ്റ് ചെയ്യാൻ.', [('A', 'wide', 'രാഹുലേ, ഡിഎം ഓട്ടോമേറ്റ് ചെയ്യാൻ 3 പ്രധാന കാര്യം?'), ('V', 'V', 'നേഹേ, ഒന്ന്, മെറ്റാ ബിസിനസ് അക്കൗണ്ട് ധർമ്മം ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ടാമത്?'), ('V', 'wide', 'രണ്ട്, 24 മണിക്കൂർ ലിമിറ്റ് ശ്രദ്ധിക്കുക.'), ('V', 'V', 'മൂന്ന്, ഫേക്ക് ബോട്ടുകൾ ഒഴിവാക്കുക, ഔദ്യോഗിക API മാത്രം.'), ('A', 'wide', 'ഇനി ഡിഎം മാനേജ്മെന്റ് എളുപ്പമാകും.')],
 '3 കാര്യം പാലിക്കൂ, \nഡിഎം എളുപ്പം.', topics.CTAS['insta'][0], theme='tip',
 cap_ml='ഡിഎം ഓട്ടോമേറ്റ് ചെയ്യാൻ മെറ്റാ ബിസിനസ് അക്കൗണ്ട്, 24 മണിക്കൂർ ലിമിറ്റ്, ഫേക്ക് ബോട്ടുകൾ ഒഴിവാക്കൽ എന്ന 3 കാര്യം ശ്രദ്ധിക്കണം. ഇത് സുരക്ഷിതവും എളുപ്പവുമായ ഡിഎം മാനേജ്മെന്റ് നൽകും. നിങ്ങൾ ഇവ പ്രാർത്ഥിക്കുന്നുണ്ടോ?',
 cap_en='For DM automation, ensure Meta business account, follow the 24-hour limit, and avoid fake bots. This ensures safe and easy DM management. Do you follow these?',
 cap_mg='DM automate cheyyaan Meta business account, 24-hour limit, fake bots ozivakkal enthu 3 kaaryam shridhikkunu. Idhu safe-um eluppayum DM management nalkum. Neeng ivu prarthikkundeyo?')

