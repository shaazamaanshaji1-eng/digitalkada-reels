# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd158', 'tuition', 'A', 'classroom', 'ട്യൂഷൻ സെന്ററിൽ ബാച്ചുകൾ\nഓൺലൈനായി കാണിക്കാമോ?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിലെ പുതിയ ബാച്ച് സ്ലോട്ടുകൾ വിദ്യാർത്ഥികളെ എങ്ങനെ അറിയിക്കും?'), ('V', 'V', 'നിമ്മീ, വെബ്സൈറ്റിൽ ലഭ്യമായ സീറ്റുകളും സമയവും തത്സമയം കാണിക്കാം.'), ('A', 'A', 'വിദ്യാർത്ഥികൾക്ക് നേരിട്ട് സ്ലോട്ട് ബുക്ക് ചെയ്യാൻ സാധിക്കുമോ?'), ('V', 'wide', 'അതെ, ലഭ്യമായ സമയവും ബാച്ചും തിരഞ്ഞെടുത്ത് ഫോം പൂരിപ്പിക്കാം.'), ('V', 'V', 'ഓരോ ബാച്ചിലെയും ആളുകളുടെ എണ്ണം കൃത്യമായി മാനേജ് ചെയ്യാനും സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ പുതിയ ബാച്ചുകൾക്ക് ഓൺലൈൻ സിസ്റ്റം വെക്കുന്നതാണ് നല്ലത്.')],
 'ബാച്ച് വിവരങ്ങൾ സുതാര്യമാക്കൂ\nഅഡ്മിഷൻ എളുപ്പമാക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ച് സമയങ്ങളും സീറ്റുകളും ഓൺലൈൻ ബുക്കിംഗ് വഴി കുട്ടികൾക്ക് തിരഞ്ഞെടുക്കാം. ഓരോ ബാച്ചിലെയും ആളുകളുടെ എണ്ണം കൃത്യമായി നിയന്ത്രിക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Display tuition center batch timings and seat availability online. Allow students to reserve slots easily and maintain optimal batch strength. Want to know how this works?',
 cap_mg='Tuition centerukalile batch samayangalum seatukalum online booking vazhi kuttikalkku thiranjedukkaam. Ooro batchileyum aalukalude ennam krithyamaayi niyanthrikkaam. Ithinekkurichu kooduthal ariyano?')

duo('bkd159', 'homestay', 'A', 'teashop', 'ഹോംസ്റ്റേ ബുക്കിംഗിൽ അഡ്വാൻസ്\nവാങ്ങുന്നത് എങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, ഹോംസ്റ്റേ ബുക്കിംഗ് ഉറപ്പാക്കാൻ അഡ്വാൻസ് പേമെന്റ് സിസ്റ്റം വേണമെന്നുണ്ടായിരുന്നു.'), ('V', 'V', 'അനൂ, ഓൺലൈൻ ബുക്കിംഗ് ചെയ്യുമ്പോൾ അഡ്വാൻസ് പേമെന്റ് തുക നിശ്ചയിക്കാം.'), ('A', 'A', 'ക്യാൻസലേഷൻ വരുമ്പോൾ തുക തിരികെ നൽകുന്ന നിയമങ്ങൾ സെറ്റ് ചെയ്യാമോ?'), ('V', 'wide', 'പറ്റും, നിങ്ങളുടെ വ്യവസ്ഥകൾ അനുസരിച്ച് പേമെന്റ് റൂളുകൾ വെക്കാം.'), ('V', 'V', 'ഇത് വഴി ആവശ്യമില്ലാത്ത ബുക്കിംഗുകളും സാമ്പത്തിക നഷ്ടവും ഒഴിവാക്കാം.'), ('A', 'wide', 'വെബ്സൈറ്റിൽ ഈ പേമെന്റ് റൂളുകൾ ഉടൻ ചേർക്കണം.')],
 'വ്യവസ്ഥകൾ മുൻകൂട്ടി നൽകാം\nനഷ്ടങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേ ബുക്കിംഗുകൾ ഉറപ്പാക്കാൻ അഡ്വാൻസ് പേമെന്റ് സംവിധാനം സഹായിക്കും. റദ്ദാക്കൽ നിയമാവലികൾ മുൻകൂട്ടി നൽകി സാമ്പത്തിക നഷ്ടം ഒഴിവാക്കാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Secure homestay reservations with built-in advance payment options. Set clear cancellation policies to protect your business revenue. Send a message to know more.',
 cap_mg='Homestay bookingukal urappaakkaan advance payment samvidhaanam sahaayikkum. Raddaakkal niyamaavalikal munkootti nalki saambathika nashtam ozhivaakkaam. Kooduthal ariyaan message cheyyoo.')

duo('bkd161', 'salon', 'B', 'shop', 'ബുക്കിംഗ് സിസ്റ്റം നിർമ്മിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ?', [('A', 'wide', 'സുരേഷേ, ഒരു ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, സേവനങ്ങളുടെ സമയം, ജീവനക്കാരുടെ കലണ്ടർ, റദ്ദാക്കൽ രീതി എന്നിവ നോക്കണം.'), ('A', 'A', 'ഇവയാണോ ഇതിന്റെ മൊത്തം ഫീച്ചറുകളും നിർമ്മാണരീതിയും തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'അതെ, ഈ ആവശ്യങ്ങൾ അനുസരിച്ചാണ് സിസ്റ്റം ഡിസൈൻ ചെയ്യുന്നത്.'), ('V', 'V', 'വ്യത്യസ്ത ബിസിനസുകൾക്ക് അനുയോജ്യമായ രീതിയിൽ ഇവ മാറ്റാം.'), ('A', 'wide', 'ആവശ്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്ത് തുടങ്ങാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='ബിസിനസ്സുകൾക്കായി ബുക്കിംഗ് സിസ്റ്റം ഒരുക്കുമ്പോൾ സർവീസ് സമയങ്ങളും റദ്ദാക്കൽ നിയമങ്ങളും കൃത്യമായി പ്ലാൻ ചെയ്യണം. നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾക്കനുസരിച്ച് ഇത് മാറ്റിയെടുക്കാം. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Plan your service durations and cancellation rules clearly when developing a booking system. Features adapt based on specific business needs. Send this to a friend starting a shop.',
 cap_mg='Businessukalkaayi booking system orukkumbol service samayangalum raddaakkal niyamangalum krithyamaayi plan cheyyanam. Ningalude business aavashyangalkkanusarichu ithu maattiyedukkaam. Puthiya kada thudangunna suhruthinu ithu ayachu kodukkoo.')
