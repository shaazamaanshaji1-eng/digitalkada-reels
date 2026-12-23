# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd147', 'clinic', 'A', 'office', 'ക്ലിനിക്കിൽ നോ-ഷോ\nകുറയ്ക്കാൻ വഴി ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിൽ ആളുകൾ ബുക്ക് ചെയ്തിട്ട് വരാതിരിക്കുന്നത് വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് വഴി ഓട്ടോമാറ്റിക് റിമൈൻഡർ അയച്ചാൽ ഇത് മാറ്റാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് രോഗികൾക്ക് സഹായമാകുന്നത്?'), ('V', 'wide', 'ബുക്കിംഗ് ഉറപ്പായാൽ ഫോണിലേക്ക് സന്ദേശവും റിമൈൻഡറും തനിയെ എത്തും.'), ('V', 'V', 'സമയം മാറ്റാനോ കാൻസൽ ചെയ്യാനോ ഉള്ള സൗകര്യവും നൽകാം.'), ('A', 'wide', 'എന്നാൽ രോഗികൾക്ക് കൃത്യസമയത്ത് എത്തുവാൻ സാധിക്കുമല്ലോ.')],
 'റിമൈൻഡർ ഉണ്ടെങ്കിൽ\nസമയനഷ്ടം ഒഴിവാക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ക്ലിനിക്കുകളിൽ രോഗികൾ ബുക്ക് ചെയ്തിട്ട് വരാതിരിക്കുന്നത് തടയാൻ ഓട്ടോമാറ്റിക് റിമൈൻഡറുകൾ സഹായിക്കും. അപ്പോയിന്റ്മെന്റ് വിവരങ്ങൾ മുൻകൂട്ടി അയക്കുന്നതിലൂടെ സമയം ലാഭിക്കാം. കൂടുതൽ അറിയാൻ ബുക്കിംഗ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Reduce no-shows at your clinic with automated appointment reminders. Patients get timely notifications and calendar updates easily. Comment BOOKING to learn more.',
 cap_mg='Clinic-il booking eduthittu aalukal varaathath thadayaan automatic reminder sahayeekkum. Samayam laabheekkaan BOOKING enn comment cheyyu.')

duo('bkd148', 'salon', 'A', 'shop', 'സലൂൺ ബുക്കിംഗ് സിസ്റ്റം\nചെയ്യും മുൻപ് ശ്രദ്ധിക്കാൻ?', [('A', 'wide', 'സുരേഷേ, സലൂണിലേക്ക് ബുക്കിംഗ് സിസ്റ്റം ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം ജീവനക്കാരുടെ സമയവും സ്ലോട്ട് ദൈർഘ്യവും കൃത്യമായി തീരുമാനിക്കണം.'), ('A', 'A', 'അഡ്വാൻസ് പെയ്മെന്റ് വേണമോ എന്ന് എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'wide', 'നിങ്ങളുടെ സർവീസ് രീതി അനുസരിച്ച് ക്യാൻസലേഷൻ റൂളുകൾ ക്രമീകരിക്കാം.'), ('V', 'V', 'കസ്റ്റമർക്ക് ഒഴിവുള്ള സ്ലോട്ടുകൾ തനിയെ തിരഞ്ഞെടുക്കാൻ സാധിക്കണം.'), ('A', 'wide', 'എന്നാൽ ഇത് സലൂൺ പ്രവർത്തനങ്ങൾ വളരെ എളുപ്പമാക്കും.')],
 'കൃത്യമായ സ്ലോട്ടുകൾ\nസേവനം എളുപ്പമാക്കും', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂണുകളിൽ ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് നൽകുന്നതിന് മുൻപ് ജീവനക്കാരുടെ സമയവും ക്യാൻസലേഷൻ റൂളുകളും നിശ്ചയിക്കേണ്ടതുണ്ട്. ശരിയായ വിവരങ്ങൾ നൽകി ബുക്കിംഗ് ലളിതമാക്കാം.',
 cap_en='Things to consider before setting up a salon slot booking system. Define staff availability and service slot duration clearly.',
 cap_mg='Salon slot booking thudangum munp staff timing, slot length ellam nannayi plan cheyyanam.')

duo('bkd149', 'consultant', 'A', 'cafe', 'കൺസൾട്ടന്റുമാർക്ക്\nഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് വേണോ?', [('A', 'wide', 'റോഷാ, കൺസൾട്ടിംഗ് സമയങ്ങൾ ഓൺലൈനായി കൊടുക്കുന്നത് ഉപയോഗപ്രദമാണോ?'), ('V', 'V', 'ആൽവിനേ, അതെ, ഉപഭോക്താക്കൾക്ക് ലഭ്യമായ സമയങ്ങൾ നേരിട്ട് കണ്ട് ബുക്ക് ചെയ്യാം.'), ('A', 'A', 'സമയവും കലണ്ടറും എങ്ങനെ മാനേജ് ചെയ്യും?'), ('V', 'wide', 'നിങ്ങളുടെ ഒഴിവുള്ള സമയം മാത്രം സിസ്റ്റത്തിൽ സെറ്റ് ചെയ്താൽ മതി.'), ('V', 'V', 'കൺഫർമേഷനും മീറ്റിംഗ് ലിങ്കും ഓട്ടോമാറ്റിക്കായി അയക്കാൻ സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഓരോരുത്തർക്കും പ്രത്യേകം മെസ്സേജ് അയക്കേണ്ടി വരില്ല.')],
 'കലണ്ടർ ഓട്ടോമേറ്റ്\nചെയ്ത് സമയം ലാഭിക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='കൺസൾട്ടന്റുമാർക്ക് സമയം പാഴാക്കാതെ അപ്പോയിന്റ്മെന്റുകൾ ക്രമീകരിക്കാൻ ഓൺലൈൻ ബുക്കിംഗ് വഴി സാധിക്കും. കലണ്ടറും സ്ലോട്ടുകളും ലളിതമായി നിയന്ത്രിക്കാം.',
 cap_en='Streamline your consulting appointments with online calendar booking systems. Let clients choose available time slots hassle-free.',
 cap_mg='Consultant-maarkk time slots online aayi nalkiyaal appointment scheduling valare eluppamaakum.')
