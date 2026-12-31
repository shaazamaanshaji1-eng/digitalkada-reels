# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd227', 'clinic', 'B', 'office', 'ക്ലിനിക്ക് അപ്പോയിന്റ്മെന്റ്\nഓൺലൈൻ വഴി ചെയ്യാൻ\nപറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിലെ അപ്പോയിന്റ്മെന്റുകൾ ഓൺലൈനാക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നേഹേ, രോഗികൾക്ക് ഒഴിവുള്ള സമയങ്ങൾ കണ്ടു സ്വന്തമായി ബുക്ക് ചെയ്യാം.'), ('A', 'A', 'അവർക്ക് ഫോണിൽ സന്ദേശം ലഭിക്കുമോ?'), ('V', 'wide', 'ബുക്കിംഗ് ഉറപ്പാകുമ്പോഴും സമയമാകുമ്പോഴും ഓട്ടോമാറ്റിക് റിമൈൻഡർ പോകും.'), ('V', 'V', 'ഡോക്ടർക്ക് അന്നത്തെ ബുക്കിംഗുകൾ ഒറ്റ സ്ഥലത്ത് കാണാനും സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ അത് പെട്ടെന്ന് ക്രമീകരിക്കാൻ നോക്കാം.')],
 'ക്ലിനിക്ക് സമയം\nകൃത്യമായി ക്രമീകരിക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ക്ലിനിക്കിൽ ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് സിസ്റ്റം കൊണ്ടുവരുന്നത് വഴി സമയം ലാഭിക്കാം. രോഗികൾക്ക് സ്വയം സമയം തിരഞ്ഞെടുക്കാൻ സാധിക്കും. ഇത് നിങ്ങളുടെ ബിസിനസ് കൂടുതൽ എളുപ്പമാക്കുമോ?',
 cap_en='Setting up an online appointment system for your clinic can save time. Patients can choose their own available slots easily. Would this help your daily operations?',
 cap_mg='Clinic-il online appointment system konduvരുന്നത് vazhi samayam laabhikaam. Patients-nu swayam samayam thiranjedukkaan saadhikkum. Ithu ningalude business kooduthal eluppamaakumo?')

duo('bkd228', 'salon', 'A', 'shop', 'സലൂൺ ബുക്കിംഗ് സമയം\nകാര്യക്ഷമമാക്കാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ആളുകൾ വരാതിരിക്കുന്നത് ഒഴിവാക്കാൻ എന്താണ് ചെയ്യുക?'), ('V', 'V', 'ബിനൂ, ഓൺലൈൻ ബുക്കിംഗിനൊപ്പം റിമൈൻഡർ സന്ദേശങ്ങൾ നൽകിയാൽ മതി.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'വരാൻ സാധിക്കാത്തവർ മുൻകൂട്ടി അറിയിക്കാൻ റൂളുകൾ വെക്കാം.'), ('V', 'V', 'ജീവനക്കാരുടെ കലണ്ടർ അനുസരിച്ച് സമയം മാറ്റാനും സാധിക്കും.'), ('A', 'wide', 'ഇത് സലൂണിലെ സമയ നഷ്ടം കുറയ്ക്കുമല്ലോ.')],
 'നോ-ഷോ കുറയ്ക്കാൻ\nകൃത്യമായ റിമൈൻഡർ', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂൺ ബുക്കിംഗുകളിൽ ആളുകൾ വരാതിരിക്കുന്നത് റിമൈൻഡറുകൾ വഴി തടയാം. സ്റ്റാഫ് കലണ്ടറുകൾ അനുസരിച്ച് സ്ലോട്ടുകൾ നൽകാം. നിങ്ങളുടെ സലൂണിൽ ഇത്തരം സിസ്റ്റം ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='Reduce no-shows in your salon with timely confirmation and reminders. Align customer slots with staff availability seamlessly. Are you using a booking system yet?',
 cap_mg='Salon booking-ukalil aalukal varaathirikkunnath reminders vazhi thadaam. Staff calendars anusarichu slots nalkaam. Ningalude salon-il itharam system upayogikkunnundo?')

duo('bkd229', 'tuition', 'A', 'classroom', 'ട്യൂഷൻ ബാച്ചുകൾ\nഓൺലൈനിൽ നൽകാൻ കഴിയുമോ?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ ബാച്ചുകളിലേക്ക് ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, പറ്റും, വിദ്യാർത്ഥികൾക്ക് ലഭ്യമായ ബാച്ചുകൾ തിരഞ്ഞെടുക്കാൻ സിസ്റ്റം ഉണ്ടാക്കാം.'), ('A', 'A', 'അഡ്വാൻസ് വിവരങ്ങൾ വാങ്ങാൻ കഴിയുമോ?'), ('V', 'wide', 'കഴിയും, അഡ്വാൻസ് പേമെന്റും റദ്ദാക്കൽ നിയമങ്ങളും ഉൾപ്പെടുത്താം.'), ('V', 'V', 'ദിവസേനയുള്ള ക്ലാസ് സമയങ്ങൾ ഒരിടത്ത് കാണാനും സാധിക്കും.'), ('A', 'wide', 'ഇത് ബാച്ച് ക്രമീകരണം കൂടുതൽ എളുപ്പമാക്കും.')],
 'ട്യൂഷൻ ബാച്ചുകൾ\nഎളുപ്പത്തിൽ ക്രമീകരിക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിൽ ബാച്ചുകളും സ്ലോട്ടുകളും ഓൺലൈനായി നൽകുന്നത് വിദ്യാർത്ഥികൾക്ക് സൗകര്യപ്രദമാണ്. സമയവും അഡ്വാൻസ് പേമെന്റ് രീതികളും മുൻകൂട്ടി നിശ്ചയിക്കാം. കൂടുതൽ അറിയാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='Offering online slot booking for tuition batches simplifies student enrolments. Set slot lengths and cancellation rules easily. Want to streamline your tuition centre?',
 cap_mg='Tuition center-ukalil batch-ukalum slots-um online-aayi nalkunnath vidyaarthikalkk saukaryapradhamaanu. Samayavum advance payment reethiyum munkootti nischayikkaam. Kooduthal ariyaan aagrahikkunnundo?')

duo('bkd230', 'homestay', 'A', 'teashop', 'ഹോംസ്റ്റേ ബുക്കിംഗ്\nഓൺലൈനിൽ എളുപ്പമാക്കാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, ഹോംസ്റ്റേയിലേക്ക് വരുന്നവർ നേരിട്ട് ബുക്ക് ചെയ്യാൻ എന്താണ് വഴി?'), ('V', 'V', 'അനൂ, ഒഴിവുള്ള ദിവസങ്ങൾ കാണിക്കുന്ന പോർട്ടൽ തയ്യാറാക്കാം.'), ('A', 'A', 'അഡ്വാൻസ് തുക മുൻകൂട്ടി വാങ്ങാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, അഡ്വാൻസ് തുകയും ക്യാൻസലേഷൻ നിയമങ്ങളും തീരുമാനിക്കാം.'), ('V', 'V', 'എല്ലാ റിസർവേഷനുകളും ഒറ്റ സ്ക്രീനിൽ കാണാനും സാധിക്കും.'), ('A', 'wide', 'ഇതൊന്ന് പരിശോധിച്ചു നോക്കാം.')],
 'ഹോംസ്റ്റേ ബുക്കിംഗ്\nഓൺ\u200cലൈനിൽ നിയന്ത്രിക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേ മുറികൾ ഓൺലൈനായി കാണിക്കാനും അഡ്വാൻസ് വാങ്ങാനും ബുക്കിംഗ് സിസ്റ്റം സഹായിക്കും. ദിവസങ്ങളുടെ ലഭ്യത കൃത്യമായി കാണിക്കാം. നിങ്ങളുടെ ഹോംസ്റ്റേയ്ക്ക് ഇത് ഉപകാരപ്പെടുമോ?',
 cap_en='Manage homestay reservations online with clear availability and booking rules. Keep track of all stay requests in one central view. Is your stay ready for online bookings?',
 cap_mg='Homestay murikal online-aayi kaanikkaanum advance vaangaanum booking system sahaayikkum. Divasangalude labhyatha krithyamaayi kaanikkaam. Ningalude homestay-kk ith upakaarappadumo?')

duo('bkd231', 'consultant', 'B', 'office', 'കൺസൾട്ടേഷൻ സമയങ്ങൾ\nഓൺലൈൻ വഴി ബുക്ക് ചെയ്യാമോ?', [('A', 'wide', 'രാഹുലേ, കൺസൾട്ടിംഗ് സമയങ്ങൾ ഓൺലൈനിൽ നൽകുന്നത് എങ്ങനെ?'), ('V', 'V', 'നേഹേ, ലഭ്യമായ സമയങ്ങൾ നൽകി ക്ലയന്റുകൾക്ക് ബുക്ക് ചെയ്യാൻ സൗകര്യം നൽകാം.'), ('A', 'A', 'സമയം മാറ്റി വെക്കാൻ അവർക്ക് സാധിക്കുമോ?'), ('V', 'wide', 'ക്യാൻസലേഷൻ റൂൾ അനുസരിച്ച് അവർക്ക് മുന്നറിയിപ്പ് ലഭിക്കും.'), ('V', 'V', 'റിമൈൻഡറുകൾ അയക്കുന്നത് വഴി നിങ്ങളുടെ സമയനഷ്ടം ഒഴിവാക്കാം.'), ('A', 'wide', 'ഇനി എല്ലാ സമയവും ഫോൺ വിളിക്കേണ്ടി വരില്ല.')],
 'കൺസൾട്ടിംഗ് സമയം\nവ്യക്തമായി ക്രമീകരിക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റുകൾക്ക് സ്വന്തം ഒഴിവുസമയങ്ങൾ ഓൺലൈനിൽ നൽകി ബുക്കിംഗുകൾ കൈകാര്യം ചെയ്യാം. കൃത്യമായ റിമൈൻഡറുകൾ വഴി സമയനഷ്ടം ഒഴിവാക്കാം. നിങ്ങളുടെ സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കുമോ?',
 cap_en='Consultants can display open slots online and collect client bookings directly. Automated reminders reduce last-minute drops. Ready to organise your schedule better?',
 cap_mg='Consultants-nu swantham ozhivusamayangal online-il nalki booking-ukal kaikaaryam cheyyaam. Krithyamaaya reminders vazhi samayanashtam ozhivakkaam. Ningalude samayam laabhikkaan ith sahaayikkumo?')

duo('bkd232', 'salon', 'B', 'canteen', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് പങ്കുവെക്കൂ', [('A', 'wide', 'അമലേ, പുതിയ സലൂൺ തുടങ്ങുമ്പോൾ ബുക്കിംഗ് എങ്ങനെ നിയന്ത്രിക്കും?'), ('V', 'V', 'ആതിരേ, ഓൺലൈനായി സമയം തിരഞ്ഞെടുക്കാവുന്ന വെബ് പോർട്ടൽ നൽകാം.'), ('A', 'A', 'അത് എങ്ങനെ പ്രവർത്തിക്കും?'), ('V', 'wide', 'കസ്റ്റമർക്ക് ഒഴിവുള്ള സമയം തിരഞ്ഞെടുത്ത് ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'കൺഫർമേഷൻ റിമൈൻഡർ മെസ്സേജ് വഴി അവർക്ക് ലഭിക്കുകയും ചെയ്യും.'), ('A', 'wide', 'ഈ വിവരം പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='പുതിയ സലൂണോ ബിസിനസോ തുടങ്ങുന്നവർക്ക് ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം വളരെ ഉപകാരപ്പെടും. അപ്പോയിന്റ്മെന്റുകൾ എളുപ്പത്തിൽ നിയന്ത്രിക്കാം. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='An online booking system helps new business owners manage appointments effortlessly. Ensure smooth slot scheduling and reminders. Send this to a friend starting a shop.',
 cap_mg='Puthiya salon-o business-o thudangunnavarkk online booking system valare upakaarappadum. Appointments eluppathil niyanthrikkaam. Puthiya kada thudangunna suhruthinn ith ayachu kodukkoo.')

duo('bkt233', 'clinic', 'B', 'office', '3 കാര്യം: ബുക്കിംഗ്\nസിസ്റ്റം ക്രമീകരിക്കും മുൻപ്', [('A', 'wide', 'രാഹുലേ, ബുക്കിംഗ് സിസ്റ്റം ഉണ്ടാക്കും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം നിങ്ങളുടെ സ്ലോട്ട് സമയവും ജീവനക്കാരുടെ കലണ്ടറും ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'അഡ്വാൻസ് പേമെന്റും ക്യാൻസലേഷൻ റൂളുകളും തീരുമാനിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, ബുക്കിംഗുകൾ ഒരിടത്ത് കാണാനുള്ള സൗകര്യം നോക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മുൻകൂട്ടി ആസൂത്രണം ചെയ്യാം.')],
 'ബുക്കിംഗ് സിസ്റ്റം\nആസൂത്രണം ചെയ്ത് തുടങ്ങൂ', topics.CTAS['book'][0], theme='tip',
 cap_ml='ബുക്കിംഗ് സിസ്റ്റം തുടങ്ങും മുൻപ് സ്ലോട്ട് സമയം, ക്യാൻസലേഷൻ നിയമങ്ങൾ, സ്റ്റാഫ് കലണ്ടർ എന്നിവ വ്യക്തമായി തീരുമാനിക്കണം. ഇത് സിസ്റ്റം എളുപ്പമാക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് ഡയറക്ട് മെസ്സേജ് അയക്കൂ.',
 cap_en='Before building a booking system, decide slot lengths, cancellation policies, and staff calendars. Proper planning ensures a smooth setup. Want to plan your booking workflow?',
 cap_mg='Booking system thudangum munp slot samayam, cancellation niyamangal, staff calendar enniva krithyamaayi theerumaanikkaam. Ith system eluppamaakkaan sahaayikkum. Kooduthal vivarangalkk direct message ayakkoo.')

