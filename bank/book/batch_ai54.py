# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd234', 'clinic', 'B', 'office', 'ക്ലിനിക്ക് അപ്പോയിന്റ്മെൻ്റ്\nഓൺലൈൻ ആകുന്നത് എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിൽ ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് സിസ്റ്റം എങ്ങനെയാണ് വർക്ക് ചെയ്യുന്നത്?'), ('V', 'V', 'നേഹേ, രോഗികൾക്ക് ഒഴിവുള്ള സമയം ഫോണിൽ കണ്ട് ബുക്ക് ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ ഡോക്ടറുടെ സമയം എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'wide', 'ഡോക്ടറുടെ ഒഴിവുള്ള സമയങ്ങളും സ്ലോട്ട് നീളവും മുൻകൂട്ടി സിസ്റ്റത്തിൽ കൊടുക്കാം.'), ('V', 'V', 'ബുക്ക് ചെയ്യുമ്പോൾ രോഗിക്ക് കൺഫർമേഷനും ഓർമ്മപ്പെടുത്തലും മെസ്സേജായി പോകും.'), ('A', 'A', 'എല്ലാ ദിവസത്തെ ബുക്കിംഗും ഒരിടത്ത് കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'കാണാം, ദിവസേനയുള്ള അപ്പോയിന്റ്മെന്റുകൾ ഒറ്റ ഡാഷ്\u200cബോർഡിൽ വ്യക്തമായി ലഭിക്കും.'), ('A', 'wide', 'ഫോൺ കോളുകൾ കുറക്കാൻ ഇത് സഹായിക്കുമല്ലോ.')],
 'ക്ലിനിക്ക് സമയം കൃത്യമാക്കാം\nഡിജിറ്റൽ ബുക്കിംഗ് വഴി', topics.CTAS['book'][0], theme='crm',
 cap_ml='ക്ലിനിക്കിൽ അപ്പോയിന്റ്മെന്റ് ക്രമീകരിക്കാൻ ഓൺലൈൻ ബുക്കിംഗ് സഹായിക്കും. രോഗികൾക്ക് സ്ലോട്ട് ബുക്ക് ചെയ്യാനും ഓർമ്മപ്പെടുത്തൽ സന്ദേശങ്ങൾ അയക്കാനും ഇതിലൂടെ സാധിക്കും. നിങ്ങളുടെ ക്ലിനിക്കിൽ ബുക്കിംഗ് സിസ്റ്റം വേണമെന്നുണ്ടോ?',
 cap_en='Learn how online appointment systems work for clinics in Kerala. Patients can choose slots and get automated reminders easily. Do you want to simplify clinic bookings?',
 cap_mg='Clinicul online appointment system engane work cheyyum enn nokkam. Patients slot book cheയ്യാനും reminder kittാനും ith sahayeekkum. Ningalkk ithu venamo?')

duo('bkd235', 'salon', 'A', 'shop', 'സലൂണിൽ അപ്പോയിന്റ്മെന്റ്\nറിമൈൻഡർ ഉപകാരപ്പെടുമോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്കിംഗ് ചെയ്തിട്ട് ആളുകൾ വരാതിരിക്കുന്നത് എങ്ങനെ തടയാം?'), ('V', 'V', 'ബിനൂ, കസ്റ്റമർമാർക്ക് ഓർമ്മപ്പെടുത്തൽ മെസ്സേജുകൾ അയക്കുന്ന സിസ്റ്റം നൽകാം.'), ('A', 'A', 'അതുകൊണ്ട് ആളുകൾ കൃത്യസമയത്ത് എത്തുമോ?'), ('V', 'wide', 'അതെ, വരുന്നതിന് തൊട്ടുമുൻപ് റിമൈൻഡർ ലഭിക്കുമ്പോൾ നോ-ഷോ വലിയ രീതിയിൽ കുറയും.'), ('V', 'V', 'റദ്ദാക്കാനുള്ള നിയമങ്ങളും സ്ലോട്ട് സമയവും മുൻകൂട്ടി നിശ്ചയിക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ സലൂണിൽ ഇത് നടപ്പിലാക്കണം.')],
 'നോ-ഷോ പൂർണ്ണമായി കുറക്കാം\nഓട്ടോമാറ്റിക് റിമൈൻഡറിലൂടെ', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂണിൽ ബുക്ക് ചെയ്ത് ആളുകൾ വരാതിരിക്കുന്നത് തടയാൻ ഓട്ടോമാറ്റിക് റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. കസ്റ്റമർമാർക്ക് കൃത്യസമയത്ത് മെസ്സേജ് അയച്ച് സമയം ലാഭിക്കാം. നിങ്ങളുടെ സലൂണിന് ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='Reduce no-shows in your salon with automated booking reminders. Set clear cancellation rules and manage customer slots efficiently. Want to implement this in your salon?',
 cap_mg='Salon-il booking eduthittu aalukal varaathirikkunnathu thadayan reminder messages sahayeekkum. Slot samayam krithyamaakkan ithu mathi. Ningaludeya salon-u ithu venamo?')

duo('bkd237', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേ റിസർവേഷൻ\nഎളുപ്പത്തിൽ ക്രമീകരിക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'ജെയ്സൺ, ഹോംസ്റ്റേയിലെ തീയതികളും ബുക്കിംഗും ഒരിടത്ത് എങ്ങനെ നിയന്ത്രിക്കും?'), ('V', 'V', 'നീതൂ, വെബ്സൈറ്റ് വഴി അതിഥികൾക്ക് ഒഴിവുള്ള ദിവസങ്ങൾ കണ്ട് റിസർവ് ചെയ്യാം.'), ('A', 'A', 'അഡ്വാൻസ് തുക മുൻകൂട്ടി വാങ്ങാൻ പറ്റുമോ?'), ('V', 'wide', 'അഡ്വാൻസ് പേയ്മെന്റ് വേണമണോ എന്നത് നിങ്ങളുടെ ബിസിനസ് രീതി അനുസരിച്ച് തീരുമാനിക്കാം.'), ('V', 'V', 'തീയതി മാറ്റുന്നതിനുള്ള നിബന്ധനകളും സിസ്റ്റത്തിൽ ചേർക്കാം.'), ('A', 'wide', 'ഡബിൾ ബുക്കിംഗ് വരുന്നത് ഒഴിവാക്കാമല്ലോ.')],
 'ഹോംസ്റ്റേ ബുക്കിംഗ് ലളിതമാക്കാം\nഡിജിറ്റൽ കലണ്ടറിലൂടെ', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേ ബുക്കിംഗുകൾ ഓൺലൈൻ കലണ്ടറിലൂടെ എളുപ്പത്തിൽ നിയന്ത്രിക്കാം. ഒഴിവുള്ള തീയതികളും അഡ്വാൻസ് വ്യവസ്ഥകളും അതിഥികൾക്ക് വ്യക്തമായി കാണിച്ചുകൊടുക്കാം. നിങ്ങളുടെ ഹോംസ്റ്റേയിൽ ഡിജിറ്റൽ സിസ്റ്റം നിർമ്മിക്കണോ?',
 cap_en='Streamline homestay room reservations with online calendar integration. Allow guests to check dates and manage advance policies without confusion. Want to digitize your homestay reservations?',
 cap_mg='Homestay dates-um reservation-um online calendar vazhi manage cheyyaam. Guests-nu easy aayi dates check cheyyaam. Ningalude homestay-kku ithu venamo?')

duo('bkd238', 'consultant', 'B', 'cafe', 'കൺസൾട്ടിംഗ് സമയങ്ങൾ\nഓൺലൈനായി നൽകുന്നത് എങ്ങനെ?', [('A', 'wide', 'റോഷാ, കൺസൾട്ടന്റിന് ഓരോ കോളും അപ്പോയിന്റ്മെന്റ് ആക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ആൽവിനേ, ഒഴിവുള്ള സമയങ്ങൾ കാണിക്കുന്ന ഓൺലൈൻ ബുക്കിംഗ് ലിങ്ക് നൽകാം.'), ('A', 'A', 'ക്ലയന്റിന് സമയം ഇഷ്ടാനുസരണം തിരഞ്ഞെടുക്കാമോ?'), ('V', 'wide', 'കസ്റ്റമർമാർക്ക് സൗകര്യപ്രദമായ സ്ലോട്ട് തിരഞ്ഞെടുത്ത് ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'മീറ്റിംഗിന് മുൻപ് രണ്ട് പേർക്കും റിമൈൻഡർ സന്ദേശം തനിയെ എത്തും.'), ('A', 'wide', 'ഫോൺ വിളിച്ച് സമയം വേസ്റ്റ് ആവില്ല.')],
 'സമയം ലാഭിക്കാം കൃത്യമായി\nഓൺലൈൻ അപ്പോയിന്റ്മെന്റിലൂടെ', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റുമാർക്ക് സമയം ലാഭിക്കാൻ ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് ലിങ്കുകൾ സഹായിക്കും. ക്ലയന്റുകൾക്ക് ഒഴിവുള്ള സമയം കണ്ട് ബുക്ക് ചെയ്യാനും റിമൈൻഡർ ലഭ്യമാക്കാനും ഇത് വഴിയൊരുക്കുന്നു. നിങ്ങളുടെ സർവീസിന് ഇത് വേണമെന്നുണ്ടോ?',
 cap_en='Convert client calls into organized consultation slots using online booking tools. Automated reminders help keep both parties punctual for sessions. Are you ready to simplify your client scheduling?',
 cap_mg='Consultant-maarkku client booking link vazhi slots manage cheyyaam. Calls kurachu samayam laabheeppaam. Ningalude business-nu ithu venamo?')

duo('bkd239', 'salon', 'A', 'teashop', 'പുതിയ കടക്ക്\nബുക്കിംഗ് സിസ്റ്റം കൊടുക്കാം', [('A', 'wide', 'വിഷ്ണൂ, പുതിയതായി സലൂൺ തുടങ്ങുന്നവർക്ക് ഓൺലൈൻ ബുക്കിംഗ് വേണോ?'), ('V', 'V', 'അനൂ, അതെ, ആദ്യമേ സ്ലോട്ട് ബുക്കിംഗ് കൊടുത്താൽ തിരക്ക് ക്രമീകരിക്കാം.'), ('A', 'A', 'ഇതിൽ എന്തൊക്കെ വിവരങ്ങളാണ് ക്രമീകരിക്കേണ്ടത്?'), ('V', 'wide', 'ജീവനക്കാരുടെ കലണ്ടറും സേവനങ്ങളുടെ സമയദൈർഘ്യവും സിസ്റ്റത്തിൽ നൽകണം.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ കൃത്യമായ സമയം പാലിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് പുതിയ കട തുടങ്ങുന്ന എന്റെ കൂട്ടുകാരന് അയക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='പുതിയ സലൂൺ തുടങ്ങുമ്പോൾ തന്നെ ബുക്കിംഗ് സിസ്റ്റം നൽകുന്നത് തിരക്ക് കുറക്കാൻ സഹായിക്കും. ജീവനക്കാരുടെ സമയവും സർവീസുകളുടെ വിവരങ്ങളും ഇതിൽ ക്രമീകരിക്കാം. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Setting up slot booking for a new salon helps manage staff schedules and avoids overcrowding from day one. Know someone starting a new shop? Send this video to that friend!',
 cap_mg='Pudhiya salon thudങ്ങുമ്പോഴേ booking system set cheythaal rush thadeyyaam. Staff calendar-um timing-um set cheyyaam. Pudhiya kada thudangunna koottukaaranu ithu ayachu kodukkoo!')

