# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd071', 'salon', 'B', 'shop', 'സലൂൺ ബുക്കിംഗിൽ\nആളുകൾ വരാതിരിക്കാറുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് ചിലർ വരാറില്ല. അത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'ബിനൂ, ബുക്കിംഗ് സ്ഥിരീകരിക്കുമ്പോൾത്തന്നെ റിമൈൻഡർ അയക്കുന്ന സിസ്റ്റം വെക്കാം.'), ('A', 'A', 'അത് മാറ്റം ഉണ്ടാക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും. വരുന്ന സമയം ഓർമ്മിപ്പിക്കുന്നതിനൊപ്പം റദ്ദാക്കാനുള്ള നിബന്ധനയും വെക്കാം.'), ('V', 'V', 'ഓരോ ജീവനക്കാരുടെയും സമയം ക്രമീകരിക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ ഒരു റിമൈൻഡർ സിസ്റ്റം ആലോചിക്കാം.')],
 'സമയബന്ധിത റിമൈൻഡർ നൽകൂ\nനഷ്ടങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂണുകളിൽ ബുക്കിംഗ് എടുത്തിട്ട് ആളുകൾ വരാതിരിക്കുന്നത് തടയാൻ ഓട്ടോമാറ്റിക് റിമൈൻഡറുകളും ക്യാൻസലേഷൻ റൂളുകളും സഹായിക്കും. വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Reduce salon no-shows by providing automated reminders and clear cancellation rules for your customers.',
 cap_mg='Salon-il no-show kurakkaan automatic reminders-um cancellation rules-um sahayeekkum. Kooduthal ariyaan direct message cheyyoo.')

duo('bkd073', 'homestay', 'A', 'home', 'ഹോംസ്റ്റേയിൽ അഡ്വാൻസ്\nവാങ്ങുന്നത് നല്ലതാണോ?', [('A', 'wide', 'അരുണേ, ഹോംസ്റ്റേ ബുക്കിംഗിന് അഡ്വാൻസ് പേമെന്റ് വാങ്ങുന്നത് നിർബന്ധമാണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, അഡ്വാൻസ് വാങ്ങുന്നത് അവസാന നിമിഷത്തെ റദ്ദാക്കലുകൾ കുറയ്ക്കും.'), ('A', 'A', 'അപ്പോ ബുക്കിംഗ് സിസ്റ്റത്തിൽ അതിനുള്ള സൗകര്യം കാണുമോ?'), ('V', 'wide', 'തീർച്ചയായും, പേമെന്റ് കഴിഞ്ഞാൽ ഉടൻ ഉറപ്പുവരുത്തുന്ന സന്ദേശം കസ്റ്റമർക്ക് പോകും.'), ('V', 'V', 'കലണ്ടർ തീയതികൾ പൂട്ടാനും ഇതിലൂടെ സാധിക്കും.'), ('A', 'wide', 'ശരിയാണ്, അഡ്വാൻസ് പേമെന്റ് സൗകര്യം തന്നെ ചേർക്കാം.')],
 'അഡ്വാൻസ് പേമെന്റ് ഉറപ്പാക്കൂ\nബുക്കിംഗ് നഷ്ടപ്പെടാതെ കാക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഹോംസ്റ്റേ ബുക്കിംഗുകൾക്ക് അഡ്വാൻസ് തുക സ്വീകരിക്കുന്നത് വഴി ഫേക്ക് ബുക്കിംഗുകൾ തടയാം. കൂടുതൽ വിവരങ്ങൾ അറിയാൻ ഡിഎം ചെയ്യൂ.',
 cap_en='Taking advance payments for homestay bookings helps avoid last-minute cancellations. Contact us for details.',
 cap_mg='Homestay booking-nu advance payment vaangunnath vazhi fake bookings thadayaam. Kooduthal ariyaan DM cheyyoo.')

duo('bkd074', 'consultant', 'A', 'office', 'കൺസൾട്ടിംഗ് സ്ലോട്ടുകൾ\nഎങ്ങനെ ക്രമീകരിക്കാം?', [('A', 'wide', 'രാഹുലേ, കൺസൾട്ടിംഗ് നടത്തുമ്പോൾ സമയം മാറ്റിവെക്കുന്നത് ഓൺലൈൻ വഴി സാധിക്കുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, നിങ്ങളുടെ സൗകര്യമുള്ള സമയം കലണ്ടറിൽ നൽകിയാൽ മതി.'), ('A', 'A', 'ആളുകൾക്ക് നേരിട്ട് വരാൻ കഴിയുമോ?'), ('V', 'wide', 'അതെ, ലഭ്യമായ സമയം കണ്ട് ആളുകൾക്ക് സ്ലോട്ട് ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'സ്ഥിരീകരണവും ഓർമ്മപ്പെടുത്തലും ഓട്ടോമാറ്റിക്കായി നടക്കും.'), ('A', 'wide', 'വളരെ നല്ല കാര്യമാണ്, കലണ്ടർ ക്രമീകരിക്കാം.')],
 'സമയം കൃത്യമായി വിഭജിക്കൂ\nസേവനം മെച്ചപ്പെടുത്തൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='കൺസൾട്ടന്റുകൾക്ക് സ്വന്തം കലണ്ടർ സമയം ഓൺലൈനായി നൽകി ബുക്കിംഗുകൾ ക്രമീകരിക്കാൻ കഴിയും. വിശദാംശങ്ങൾക്ക് കമന്റ് ചെയ്യുക.',
 cap_en='Consultants can easily display their available slots online and automate meeting confirmations.',
 cap_mg='Consultant-maarkk സ്വന്തം calendar time online-aayi nalki booking-ukal set cheyyaam. Comment cheyyoo.')

duo('bkd075', 'salon', 'B', 'teashop', 'സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന്\nബുക്കിംഗ് വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ സുഹൃത്ത് പുതിയ സലൂൺ തുടങ്ങുകയാണ്. ബുക്കിംഗ് സിസ്റ്റം ആവശ്യമുണ്ടോ?'), ('V', 'V', 'അനൂ, ഉണ്ട്, തുടക്കത്തിലേ ജീവനക്കാരുടെ കലണ്ടർ സജ്ജമാക്കാൻ അത് സഹായിക്കും.'), ('A', 'A', 'ഫോൺ വഴി എടുത്താൽ പോരെ?'), ('V', 'wide', 'ഫോണിൽ ചെയ്യുമ്പോൾ സമയം വീണ്ടും ബുക്ക് ചെയ്യപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഓൺലൈൻ സിസ്റ്റത്തിൽ ഒഴിവുള്ള സമയം കസ്റ്റമർക്ക് വ്യക്തമായി കാണാം.'), ('A', 'wide', 'എന്നാൽ ഈ വിഷയം ഞാൻ അവനുമായി സംസാരിക്കാം.')],
 'സലൂൺ തുടങ്ങുന്നവർക്ക്\nഈ വിവരങ്ങൾ അയച്ചുകൊടുക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='പുതിയ സലൂൺ തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് ഡിജിറ്റൽ സ്ലോട്ട് ബുക്കിംഗ് സംവിധാനം വലിയ രീതിയിൽ സഹായകരമാകും. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Setting up a digital slot booking system helps new salon owners avoid overlapping schedules. Send this to a friend starting a shop.',
 cap_mg='Puthiya salon thudangunna suhruthine ee video ayachu kodukkoo.')

duo('bkt076', 'clinic', 'B', 'office', '3 കാര്യം: ബുക്കിംഗ്\nസിസ്റ്റം സെറ്റ് ചെയ്യുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബുക്കിംഗ് സിസ്റ്റം വെക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ഒന്നാമതായി, ലഭ്യമായ സ്ലോട്ട് സമയം വ്യക്തമായി തീരുമാനിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'റദ്ദാക്കൽ നിബന്ധനകളും ഓർമ്മപ്പെടുത്തൽ മെസ്സേജുകളും ക്രമീകരിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, മുൻകൂർ തുക വാങ്ങണമോ എന്നും തീരുമാനിക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും മനസ്സിൽ വെച്ച് മുന്നോട്ട് പോകാം.')],
 'ശരിയായ വിവരങ്ങൾ തിരഞ്ഞെടുക്കൂ\nപ്രവർത്തനം എളുപ്പമാക്കൂ', topics.CTAS['book'][0], theme='tip',
 cap_ml='ഒരു ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം നിർമ്മിക്കുമ്പോൾ സ്ലോട്ട് സമയം, റദ്ദാക്കൽ നിയന്ത്രണങ്ങൾ, മുൻകൂർ തുക എന്നിവ കൃത്യമായി ചിന്തിച്ച് തീരുമാനിക്കണം. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യുക.',
 cap_en='Key things to decide before setting up a booking system: slot length, cancellation rules, and advance payments.',
 cap_mg='Booking system set cheyyum munpu slot time, cancellation rule, advance payment enniva theerumanikkanam. Kooduthal ariyaan comment cheyyoo.')

