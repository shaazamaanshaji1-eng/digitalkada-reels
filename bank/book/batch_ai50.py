# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd214', 'salon', 'B', 'shop', 'സലൂണിൽ ബുക്കിംഗ് ആളുകൾ\nമറന്നു പോകുന്നത് എങ്ങനെ തടയാം?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ സമയം ബുക്ക് ചെയ്തിട്ട് പലരും കൃത്യസമയത്ത് വരുന്നില്ല.'), ('V', 'V', 'ബിനൂ, നോ-ഷോ കുറയ്ക്കാൻ ബുക്കിംഗ് സമയത്ത് ഓട്ടോമാറ്റിക് റിമൈൻഡർ അയക്കുന്ന സിസ്റ്റം വെക്കാം.'), ('A', 'A', 'അതുകൊണ്ട് മാത്രം ആളുകൾ വരുമോ?'), ('V', 'wide', 'സ്ലോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ചെറിയൊരു അഡ്വാൻസ് തുക വാങ്ങുന്ന രീതിയും ക്രമീകരിക്കാം.'), ('V', 'V', 'ക്ലാരിറ്റിയുള്ള ക്യാൻസലേഷൻ പോളിസിയും റിമൈൻഡറും ഉള്ളപ്പോൾ ആളുകൾ സമയം പാലിക്കും.'), ('A', 'wide', 'ഇത് സലൂണിന്റെ സമയം പാഴാകുന്നത് തടയും.')],
 'റിമൈൻഡർ നൽകൂ\nനോ-ഷോ കുറയ്ക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂണുകളിൽ ആളുകൾ സ്ലോട്ട് ബുക്ക് ചെയ്ത ശേഷം വരാതിരിക്കുന്നത് തടയാൻ ഓട്ടോമാറ്റിക് റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ ബുക്കിംഗ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Reduce no-shows in your salon using automated reminders and clear slot bookings. Comment BOOKING to learn more.',
 cap_mg='Salon-il no-show kurakkan reminder system engane set cheyyam? Kooduthal ariyan BOOKING enn comment cheyyu.')

duo('bkd215', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ സെന്ററിൽ ബാച്ചുകൾ\nഓൺലൈനായി കാണിക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിലെ ബാച്ച് സമയങ്ങളും ഒഴിവുകളും കാണിക്കാൻ വഴി വേണം.'), ('V', 'V', 'നിമ്മീ, ഓൺലൈൻ ബുക്കിംഗ് പേജ് വഴി വിദ്യാർത്ഥികൾക്ക് ഒഴിവുള്ള ബാച്ചുകൾ കണ്ട് സീറ്റ് ഉറപ്പാക്കാം.'), ('A', 'A', 'ബാച്ച് വലുപ്പം എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'wide', 'ഓരോ ബാച്ചിലെയും പരമാവധി സീറ്റുകളുടെ എണ്ണം സിസ്റ്റത്തിൽ മുൻകൂട്ടി നിശ്ചയിക്കാം.'), ('V', 'V', 'സീറ്റുകൾ നിറഞ്ഞാൽ സിസ്റ്റം സ്വയം ആ ബാച്ചിലേക്കുള്ള ബുക്കിംഗ് അവസാനിപ്പിക്കും.'), ('A', 'wide', 'ഇത് ബാച്ച് മാനേജ്മെന്റ് എളുപ്പമാക്കും.')],
 'ഡിജിറ്റൽ ബുക്കിംഗ്\nഎളുപ്പമുള്ള ക്ലാസുകൾ', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ചുകളും സീറ്റ് ലഭ്യതയും വ്യക്തമായി കാണിക്കാൻ സ്ലോട്ട് ബുക്കിംഗ് സിസ്റ്റം സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് ബുക്കിംഗ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Manage tuition center batches and seat availability easily with online booking tools. Comment BOOKING to get started.',
 cap_mg='Tuition center batch availability online aayi kaanikkam. Booking manage cheyyan BOOKING enn comment cheyyu.')

duo('bkd216', 'consultant', 'A', 'office', 'കൺസൾട്ടിംഗ് സമയങ്ങൾ ഓൺലൈനായി\nഎങ്ങനെ ബുക്ക് ചെയ്യിക്കാം?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമേഴ്സ് എപ്പോൾ വേണമെങ്കിലും വിളിച്ച് സമയം ചോദിക്കുന്നത് ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ ലഭ്യമായ സമയങ്ങൾ മാത്രം കാണിക്കുന്ന ഒരു ബുക്കിംഗ് കലണ്ടർ നൽകാം.'), ('A', 'A', 'അവർക്ക് ഇഷ്ടമുള്ള സമയം തിരഞ്ഞെടുക്കാനാകുമോ?'), ('V', 'wide', 'അതെ, ലഭ്യമായ സ്ലോട്ടുകളിൽ നിന്നും സമയം തിരഞ്ഞെടുത്ത് വിവരങ്ങൾ നൽകാൻ സാധിക്കും.'), ('V', 'V', 'ബുക്കിംഗ് പൂർത്തിയായാൽ ഇരുവർക്കും സ്ഥിരീകരണ സന്ദേശം ഉടൻ ലഭിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് സമയം ലാഭിക്കാൻ സഹായിക്കും.')],
 'കലണ്ടർ സെറ്റ് ചെയ്യൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='കൺസൾട്ടന്റുകൾക്ക് തങ്ങളുടെ ഒഴിവുസമയങ്ങൾ മാത്രം കാണിച്ചു കൊണ്ട് അപ്പോയിന്റ്മെന്റുകൾ സ്വീകരിക്കാം. കൂടുതൽ അറിയാൻ ബുക്കിംഗ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Consultants can share availability and take online appointments easily. Comment BOOKING for details.',
 cap_mg='Consultant timing easily online set cheyyam. Kooduthal ariyan BOOKING enn comment cheyyu.')

duo('bkd217', 'homestay', 'B', 'home', 'ഹോംസ്റ്റേ ബുക്കിംഗ് സിസ്റ്റത്തിൽ\nഅഡ്വാൻസ് എങ്ങനെ വാങ്ങാം?', [('A', 'wide', 'അരുണേ, ഹോംസ്റ്റേയിൽ മുറികൾ ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് വാങ്ങാൻ സിസ്റ്റം വേണം.'), ('V', 'V', 'സ്നേഹേ, വെബ്സൈറ്റ് വഴി തീയതികൾ തിരഞ്ഞെടുത്ത് തുക അടച്ച് ബുക്കിംഗ് പൂർത്തിയാക്കാം.'), ('A', 'A', 'ഡബിൾ ബുക്കിംഗ് വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ഒരു തീയതി ബുക്ക് ചെയ്താൽ അത് സിസ്റ്റത്തിൽ താനേ ബ്ലോക്ക് ആകും.'), ('V', 'V', 'മുറികളുടെ ലഭ്യതയും തീയതികളും ഉപഭോക്താക്കൾക്ക് തത്സമയം കാണാൻ സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് പെട്ടെന്ന് തുടങ്ങി വെക്കാം.')],
 'ഹോംസ്റ്റേ ബുക്കിംഗ്\nഡിജിറ്റൽ ആക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='ഹോംസ്റ്റേകളിൽ തീയതികളും അഡ്വാൻസ് പേമെന്റും കൃത്യമായി കൈകാര്യം ചെയ്യാൻ ഓൺലൈൻ സിസ്റ്റം സഹായിക്കും. കൂടുതൽ അറിയാൻ ബുക്കിംഗ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Automate homestay bookings and advance payments seamlessly. Comment BOOKING to learn more.',
 cap_mg='Homestay reservation and advance payment tool set cheyyaam. Kooduthal ariyan BOOKING enn comment cheyyu.')

duo('bkd218', 'salon', 'B', 'teashop', 'സലൂണിൽ അപ്പോയിന്റ്മെന്റ് സിസ്റ്റം\nതുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന് സ്ലോട്ട് ബുക്കിംഗ് സിസ്റ്റം നൽകണം.'), ('V', 'V', 'അനൂ, ആദ്യം സർവീസുകളുടെ സമയവും അവിടെയുള്ള സ്റ്റാഫുകളുടെ കലണ്ടറും തീരുമാനിക്കണം.'), ('A', 'A', 'മറ്റു എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ക്യാൻസലേഷൻ നിയന്ത്രണങ്ങളും മുൻകൂർ തുക വാങ്ങുന്നുണ്ടോ എന്നതും നിശ്ചയിക്കണം.'), ('V', 'V', 'ഈ കാര്യങ്ങൾ അടിസ്ഥാനമാക്കിയാണ് ഡിജിറ്റൽ സിസ്റ്റം തയ്യാറാക്കുന്നത്.'), ('A', 'wide', 'ഈ വിവരം സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ സലൂൺ തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ് സിസ്റ്റം തുടങ്ങുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. പുതിയ സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Key steps before launching a slot booking system for salons. Share this with a friend starting a new salon.',
 cap_mg='Salon booking system thudangum munpu ariyenda karyangal. Ee video puthiya salon thudangunna suhruthinu ayachu kodukkoo.')
