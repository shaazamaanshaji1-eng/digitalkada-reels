# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd240', 'clinic', 'B', 'office', 'ആപ്പ് പുതിയ വേർഷനിലേക്ക്\nഅപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിലെ ബുക്കിംഗ് ആപ്പ് ഉണ്ടാക്കിയ ശേഷം അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, ഫോണുകളുടെ പുതിയ വേർഷൻ വരുമ്പോൾ ആപ്പും അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'അപ്ഡേറ്റ് ചെയ്യാതിരുന്നാൽ എന്താ സംഭവിക്കുക?'), ('V', 'wide', 'പുതിയ ഫോണുകളിൽ ആപ്പ് തുറക്കാതാവുകയോ സാങ്കേതിക തകരാറുകൾ വരികയോ ചെയ്യാം.'), ('V', 'V', 'ആപ്പ് സ്റ്റോറുകളുടെ പുതിയ നിയമങ്ങൾ അനുസരിച്ചുള്ള മാറ്റങ്ങളും വരുത്തേണ്ടി വരും.'), ('A', 'wide', 'മൈന്റനൻസ് കാര്യങ്ങൾ ഡെവലപ്പറോടു ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'കൃത്യമായ അപ്ഡേറ്റ്\nആപ്പിന് നിർബന്ധം', topics.CTAS['app'][0], theme='crm',
 cap_ml='മൊബൈൽ ആപ്പുകൾ നിർമ്മിച്ചാൽ മാത്രം പോരാ, കൃത്യമായ അപ്ഡേറ്റുകൾ നൽകണം. ഫോണുകളുടെ പുതിയ സോഫ്റ്റ്വെയർ വേർഷനുകളിൽ ആപ്പ് ശരിയായി പ്രവർത്തിക്കാൻ ഇത് വേണം. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Building a mobile app is not enough; ongoing updates are essential. Apps need updates to work smoothly on new OS versions. What are your questions?',
 cap_mg='Mobile appukal nirmichal mathra pora, krithyamaya updates nalkanam. Phoneukalude puthiya OS versionkalil app sariyaayi pravarthikkan ithu venam. Ningalude chodyangal comment cheyyu.')

duo('apd241', 'startup_founder', 'A', 'cafe', 'ബുക്കിംഗ് ആപ്പ് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'റോഷാ, റിസോർട്ട് ബുക്കിംഗിനായി ഒരു ആപ്പ് ചെയ്യുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം ഇപ്പോൾ ബുക്കിംഗ് കൈകാര്യം ചെയ്യുന്ന രീതി വ്യക്തമാക്കണം.'), ('A', 'A', 'അത് ഡെവലപ്പർക്ക് പറഞ്ഞു കൊടുത്താൽ മതിയോ?'), ('V', 'wide', 'അതെ, നിലവിലുള്ള സ്റ്റാഫിന്റെ പ്രവർത്തന രീതി അനുസരിച്ച് വേണം ആപ്പ് പ്ലാൻ ചെയ്യാൻ.'), ('V', 'V', 'ഫീച്ചറുകളും സ്ക്രീനുകളും കൂടുമ്പോൾ സമയവും ജോലിയും കൂടും.'), ('A', 'wide', 'എന്നാൽ ബുക്കിംഗ് പ്രോസസ് കൃത്യമായി എഴുതി തയ്യാറാക്കാം.')],
 'പ്രവർത്തന രീതി മനസ്സിലാക്കി\nആപ്പ് നിർമ്മിക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='ബുക്കിംഗ് സിസ്റ്റങ്ങൾ പ്ലാൻ ചെയ്യുമ്പോൾ നിലവിലെ ബിസിനസ് രീതി കൃത്യമായി ഡെവലപ്പറെ അറിയിക്കണം. സ്ക്രീനുകളുടെ എണ്ണം അനുസരിച്ചാണ് നിർമ്മാണം തീരുമാനിക്കുന്നത്. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='When planning a booking system, clearly explain your current operations to the developer. Features and screen counts decide the effort. Comment your doubts below.',
 cap_mg='Booking systemkal plan cheyyumpol nilavile business reethi krithyamayi developerne ariyikanam. Screenkalude ennam anusarichaan nirmaanam theerumanikkunnath. Ningalude chodyangal comment cheyyu.')

