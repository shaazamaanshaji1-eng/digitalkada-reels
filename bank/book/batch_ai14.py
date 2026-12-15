# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd065', 'clinic', 'A', 'office', 'ക്ലിനിക്കിലെ അപ്പോയിന്റ്മെന്റ് തിരക്ക്\nഎങ്ങനെ നിയന്ത്രിക്കാം?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിൽ ദിവസവും ബുക്കിംഗിനായി ഫോൺ വിളികൾ വന്ന് ബുദ്ധിമുട്ടുകയാണ്.'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് സിസ്റ്റം വഴി രോഗികൾക്ക് ഒഴിവുള്ള സമയം തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് രോഗികൾക്ക് സഹായകരമാകുന്നത്?'), ('V', 'wide', 'രോഗികൾക്ക് സമയം തിരഞ്ഞെടുക്കുമ്പോൾ തന്നെ ഫോണിൽ സ്ഥിരീകരണ സന്ദേശം ലഭിക്കും.'), ('V', 'V', 'ഇത് ഡോക്ടർമാരുടെ അന്നത്തെ സമയം കൃത്യമായി ക്രമീകരിക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് ഉടൻ തന്നെ സെറ്റ് ചെയ്യണമല്ലോ.')],
 'ഡിജിറ്റൽ ബുക്കിംഗ് വഴി\nതിരക്കുകൾ ഒഴിവാക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='ക്ലിനിക്കിലെ അപ്പോയിന്റ്മെന്റ് തിരക്കുകൾ കാരണം ബുദ്ധിമുട്ടുകയാണോ? ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് സിസ്റ്റം വഴി രോഗികൾക്ക് ഒഴിവുള്ള സമയം സ്വയം തിരഞ്ഞെടുക്കാൻ സാധിക്കും. ഇത് സമയം ലാഭിക്കാൻ സഹായിക്കുമോ?',
 cap_en='Managing clinic appointments efficiently with an online system. Patients can choose available slots easily. Would this help your daily scheduling?',
 cap_mg='Clinickile appointment thirakukal karanam budhimuttukayano? Online appointment system vazhi patientsinu ozhivulla samayam thiranjedukkan sadhikkum. Ithu samayam labhickan sahayikumo?')

duo('bkd066', 'salon', 'B', 'shop', 'സലൂണിൽ കസ്റ്റമർ വരാതിരിക്കുന്നത്\nഎങ്ങനെ തടയാം?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് ആളുകൾ വരാതിരിക്കുന്നത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'ബിനൂ, സ്വയം പ്രവർത്തിക്കുന്ന റിമൈൻഡർ സന്ദേശങ്ങൾ വഴി ഇത് ഒരുപരിധി വരെ തടയാം.'), ('A', 'A', 'റിമൈൻഡർ മാത്രം അയച്ചാൽ ഇത് ശരിയാകുമോ?'), ('V', 'wide', 'സമയത്തിന് മുൻപ് സന്ദേശം എത്തുമ്പോൾ ആളുകൾ സ്ലോട്ട് റദ്ദാക്കുകയോ മാറ്റുകയോ ചെയ്യും.'), ('V', 'V', 'ഇതുവഴി ഒഴിവുവരുന്ന സ്ലോട്ടുകൾ മറ്റൊരാൾക്ക് നൽകാൻ സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ റിമൈൻഡർ സിസ്റ്റം നൽകുന്നത് നന്നായിരിക്കും.')],
 'കൃത്യമായ റിമൈൻഡർ നൽകൂ\nസമയനഷ്ടം ഒഴിവാക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂണിൽ അപ്പോയിന്റ്മെന്റ് എടുത്ത് വരാതിരിക്കുന്നത് തടയാൻ ഓട്ടോമാറ്റിക് റിമൈൻഡർ സഹായിക്കും. സമയം കൃത്യമായി അറിയിക്കുന്നത് വഴി നഷ്ടം കുറയ്ക്കാം. നിങ്ങളുടെ സലൂണിൽ ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='Reduce no-shows in your salon with automatic reminders. Timely alerts help manage cancellations efficiently. Do you need this for your business?',
 cap_mg='Salonil appointment eduthu varathirikkunnathu thadayan automatic reminder sahayikkum. Samayam krithyamayi ariyikkunnathu vazhi nashtam kuraykkam. Ningalude salonil ithu aavashyamundo?')

duo('bkd067', 'tuition', 'A', 'classroom', 'ട്യൂഷൻ ബാച്ചുകൾ എളുപ്പത്തിൽ\nഎങ്ങനെ ക്രമീകരിക്കാം?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിൽ വിദ്യാർത്ഥികളുടെ ബാച്ച് ബുക്കിംഗ് കൈകാര്യം ചെയ്യാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നിമ്മീ, ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വഴി ഓരോ ബാച്ചിലെയും ഒഴിവുകൾ കാണിക്കാൻ സാധിക്കും.'), ('A', 'A', 'അഡ്വാൻസ് പെയ്മെന്റ് ഇതിൽ ഉൾപ്പെടുത്താൻ കഴിയുമോ?'), ('V', 'wide', 'വേണമെങ്കിൽ അഡ്വാൻസ് പെയ്മെന്റും റദ്ദാക്കൽ നിബന്ധനകളും മുൻകൂട്ടി വെക്കാവുന്നതാണ്.'), ('V', 'V', 'ഓരോ സ്ഥാപനത്തിന്റെ ആവശ്യത്തിനനുസരിച്ച് രീതികൾ വ്യത്യാസപ്പെടും.'), ('A', 'wide', 'ബാച്ചുകൾ കൃത്യമാക്കാൻ ഈ വഴി നോക്കാം.')],
 'ബാച്ചുകൾ കൃത്യമായി ക്രമീകരിക്കൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ച് ബുക്കിംഗുകൾ ഓൺലൈൻ വഴി വളരെ എളുപ്പത്തിൽ ചെയ്യാം. ഓരോ ബാച്ചിലെയും സ്ലോട്ടുകൾ വ്യക്തമായി കാണിക്കാൻ ഇതിലൂടെ സാധിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയേണ്ടേ?',
 cap_en='Manage tuition batches easily with online slot booking. Show seat availability clearly to students and parents. Want to know how to set this up?',
 cap_mg='Tuition centerukalile batch bookingukal online vazhi valare eluppathil cheyyam. Ooro batchileyum slotukal vyakthamayi kaanickan ithiloode sadhikkum. Ithinekurichu kooduthal ariyendee?')

duo('bkd068', 'homestay', 'B', 'home', 'ഹോംസ്റ്റേ ബുക്കിംഗ് ഡബിളാകുന്നത്\nഎങ്ങനെ തടയാം?', [('A', 'wide', 'അരുണേ, ഹോംസ്റ്റേയിൽ ഒരേ ദിവസം ഒന്നിലധികം ബുക്കിംഗ് വരുന്നത് തലവേദനയാണ്.'), ('V', 'V', 'സ്നേഹേ, ഡിജിറ്റൽ ബുക്കിംഗ് വഴി ഒഴിവുള്ള തീയതികൾ മാത്രം ഉപഭോക്താക്കൾക്ക് കാണിക്കാം.'), ('A', 'A', 'അപ്പോൾ നേരിട്ട് വിളിക്കുന്നവരുടെ കാര്യത്തോ?'), ('V', 'wide', 'എല്ലാ ബുക്കിംഗുകളും ഒരു സ്ഥലത്ത് തന്നെ ക്രമീകരിച്ച് കാണാൻ ഇതിലൂടെ സാധിക്കും.'), ('V', 'V', 'ഇത് ഡബിൾ ബുക്കിംഗ് പൂർണ്ണമായും ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ കലണ്ടർ സിസ്റ്റം ഉടൻ നടപ്പിലാക്കണം.')],
 'ഡബിൾ ബുക്കിംഗ് ഒഴിവാക്കൂ\nസമാധാനം നേടൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേകളിൽ ഒരേ റൂം രണ്ടുപേർ ബുക്ക് ചെയ്യുന്ന പ്രശ്നം നേരിടുന്നുണ്ടോ? ഡിജിറ്റൽ കലണ്ടർ സിസ്റ്റം വഴി ബുക്കിംഗുകൾ ഒരിടത്ത് കാണാം. ഇത് ഉപകാരപ്പെടില്ലേ?',
 cap_en='Avoid double bookings at your homestay with a unified booking calendar. Track all dates in one single view. Would this solve your reservation issues?',
 cap_mg='Homestayukalil oree room randu per book cheyyunna prashnam neridunnundo? Digital calendar system vazhi bookingukal oridathu kaanam. Ithu upakarapaddille?')

duo('bkd069', 'consultant', 'B', 'office', 'കൺസൾട്ടിംഗ് സമയം ഓൺലൈനിൽ\nഎങ്ങനെ നൽകാം?', [('A', 'wide', 'രാഹുലേ, കൺസൾട്ടിംഗ് സേവനങ്ങൾക്കായി സമയം മാറ്റിവെക്കാൻ ഫോൺ കോളുകൾ മാറ്റേണ്ടി വരുന്നു.'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ ലഭ്യത അടിസ്ഥാനമാക്കി വെബ്സൈറ്റിൽ സ്ലോട്ടുകൾ നൽകാവുന്നതാണ്.'), ('A', 'A', 'ക്ലയന്റുകൾക്ക് ഇത് ഉപയോഗിക്കാൻ എളുപ്പമായിരിക്കുമോ?'), ('V', 'wide', 'ക്ലയന്റുകൾക്ക് തങ്ങൾക്ക് അനുയോജ്യമായ സമയം തിരഞ്ഞെടുത്ത് ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'സ്ഥിരീകരണവും റിമൈൻഡറും തനിയെ അയക്കാൻ സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് സമയം ലാഭിക്കാൻ സഹായിക്കും.')],
 'സേവനങ്ങൾ ഡിജിറ്റലാക്കൂ\nസമയം ബാക്കിവെക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റുമാർക്ക് സമയം ക്രമീകരിക്കാൻ ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വളരെ മികച്ചതാണ്. ക്ലയന്റുകൾക്ക് സൗകര്യപ്രദമായ സമയം സ്വയം തിരഞ്ഞെടുക്കാം. ഈ രീതി നടപ്പിലാക്കാൻ താല്പര്യമുണ്ടോ?',
 cap_en='Consultants can organize their client meetings smoothly using online booking slots. Allow clients to pick convenient times. Ready to simplify your workflow?',
 cap_mg='Consultantmarcku samayam krameekarikkan online slot booking valare mikachathanu. Clientukalkku soukaryapradhamaya samayam swayam thiranjedukkam. Ee reethi nadappilakkan thalperyamundo?')
