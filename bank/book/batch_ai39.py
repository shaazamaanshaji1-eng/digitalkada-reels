# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd163', 'salon', 'A', 'shop', 'സലൂണിൽ വരാത്തവരെ കുറയ്ക്കാൻ\nറിമൈൻഡർ നൽകണോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് വരാത്തവർ കാരണം ഒരുപാട് സമയം നഷ്ടമാകുന്നുണ്ട്.'), ('V', 'V', 'ബിനൂ, അത് മാറ്റാൻ അപ്പോയിന്റ്മെന്റിന് മുൻപായി ഒരു റിമൈൻഡർ മെസേജ് നൽകിയാൽ മതി.'), ('A', 'A', 'ഓരോരുത്തർക്കും നമ്മൾ നേരിട്ട് മെസേജ് അയക്കണോ?'), ('V', 'wide', 'വേണ്ട, ബുക്കിംഗ് സിസ്റ്റം വഴി ഓട്ടോമാറ്റിക് ആയി റിമൈൻഡറുകൾ അയക്കാൻ സാധിക്കും.'), ('V', 'V', 'ഇത് വഴി വരാൻ കഴിയാത്തവർ നേരത്തെ അറിയിക്കുകയും ആ സ്ലോട്ട് മറ്റൊരാൾക്ക് നൽകാനും കഴിയും.'), ('A', 'wide', 'ശരിയാണ്, അനാവശ്യമായ സമയനഷ്ടം ഒഴിവാക്കാൻ ഇത് നല്ലതാണ്.')],
 'റിമൈൻഡറുകൾ വഴി\nസമയം ലാഭിക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ ബിസിനസ്സിൽ ബുക്കിംഗ് ചെയ്തിട്ട് വരാത്തവർ വലിയൊരു നഷ്ടമാണ്. ഓട്ടോമാറ്റിക് റിമൈൻഡറുകൾ വഴി ഇത് ഒരു പരിധി വരെ കുറയ്ക്കാം. നിങ്ങളുടെ സലൂണിന് ഒരു സ്മാർട്ട് ബുക്കിംഗ് സിസ്റ്റം ആവശ്യമാണോ?',
 cap_en='No-shows are a loss for salon businesses. Automatic reminders can help reduce this problem and save time. Do you need a smart booking system for your salon?',
 cap_mg='Salon business-il no-show kurakkan automatic reminders sahayikkum. Customer-inu sms vazhi reminder nalkam. Ningalude salon-inu booking system aavashyamundo?')

duo('bkd164', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ ബാച്ചുകൾ ഓൺലൈനായി\nഎങ്ങനെ മാനേജ് ചെയ്യാം?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിലെ ഓരോ ബാച്ചിലെയും തിരക്ക് നിയന്ത്രിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നിമ്മീ, ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വഴി ഓരോ ബാച്ചിലും എത്ര പേർ ഉണ്ടെന്ന് മുൻകൂട്ടി അറിയാം.'), ('A', 'A', 'ബാച്ച് നിറഞ്ഞാൽ ബുക്കിംഗ് തടയാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ ബാച്ചിലും പരമാവധി എത്ര കുട്ടികൾ വേണമെന്ന് നമുക്ക് സെറ്റ് ചെയ്യാം.'), ('V', 'V', 'അഡ്മിൻ പാനൽ വഴി ടീച്ചർമാർക്ക് ഓരോ ദിവസത്തെയും കുട്ടികളുടെ എണ്ണം പരിശോധിക്കാം.'), ('A', 'wide', 'ബാച്ചുകൾ കൃത്യമായി കൊണ്ടുപോകാൻ ഇത് സഹായിക്കും.')],
 'ബാച്ചുകൾ സ്മാർട്ടായി\nമാനേജ് ചെയ്യാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ചുകൾ ഓൺലൈനായി പ്ലാൻ ചെയ്യുന്നത് അഡ്മിഷൻ നടപടികൾ എളുപ്പമാക്കും. ഓരോ ക്ലാസ്സിലെയും കുട്ടികളുടെ എണ്ണം കൃത്യമായി അറിയാൻ ഇത് സഹായിക്കുന്നു. നിങ്ങളുടെ ട്യൂഷൻ സെന്ററിന് ഒരു പോർട്ടൽ വേണോ?',
 cap_en='Managing tuition batches online makes the admission process smoother. It helps in tracking the number of students in each class. Do you need a portal for your tuition center?',
 cap_mg='Tuition center-ile batch-ukal online-aayi manage cheyyunnath eluppamanu. Oro class-ilum ethra kuttikalundo ennariyamo? Ningalku tuition portal veno?')

duo('bkd165', 'consultant', 'B', 'gulfoffice', 'കൺസൾട്ടന്റിന്റെ സമയം എങ്ങനെ\nഓൺലൈനിൽ ബുക്ക് ചെയ്യാം?', [('A', 'wide', 'ആസിഫേ, കൺസൾട്ടിംഗിനായി ആളുകൾ എപ്പോഴും വിളിച്ചു ചോദിക്കുന്നത് ഒഴിവാക്കണം.'), ('V', 'V', 'ഷഹാനേ, നിങ്ങൾ ഒഴിവുള്ള സമയം വെബ്സൈറ്റിൽ കാണിച്ചാൽ അവർക്ക് നേരിട്ട് ബുക്ക് ചെയ്യാം.'), ('A', 'A', 'ഓരോ മീറ്റിംഗിനും നിശ്ചിത സമയം കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ഓരോ സ്ലോട്ടിന്റെയും ദൈർഘ്യം നിങ്ങൾക്ക് തീരുമാനിക്കാം.'), ('V', 'V', 'ബുക്കിംഗ് കഴിഞ്ഞാൽ ഉടൻ സൂം അല്ലെങ്കിൽ ഗൂഗിൾ മീറ്റ് ലിങ്ക് അയക്കാനും സാധിക്കും.'), ('A', 'wide', 'അപ്പോൾ മീറ്റിംഗുകൾ എല്ലാം ഓട്ടോമാറ്റിക് ആയി നടക്കുമല്ലേ.')],
 'ഷെഡ്യൂളിംഗ് ഇനി\nഓട്ടോമാറ്റിക്', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റുമാർക്ക് തങ്ങളുടെ സമയം ഓൺലൈനായി ഷെഡ്യൂൾ ചെയ്യുന്നത് വഴി വിളികൾ കുറയ്ക്കാനും കാര്യക്ഷമത കൂട്ടാനും സാധിക്കും. മീറ്റിംഗ് ലിങ്കുകൾ വരെ ഓട്ടോമാറ്റിക് ആയി അയക്കാം. നിങ്ങളുടെ ബിസിനസ്സ് ഓട്ടോമേറ്റ് ചെയ്യണോ?',
 cap_en='Consultants can reduce phone calls and increase efficiency by scheduling their time online. Meeting links can be sent automatically. Do you want to automate your business?',
 cap_mg='Consultant-markku scheduling online akkunnath vazhi call-ukal kurakkam. Meeting links automatic aayi ayakkanum sadhikkum. Ningalku automation veno?')
