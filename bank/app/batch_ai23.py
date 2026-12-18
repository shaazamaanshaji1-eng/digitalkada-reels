# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd100', 'delivery_business', 'A', 'office', 'കസ്റ്റമർ ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ഡെലിവറി ബിസിനസിന് പുതിയ ആപ്പ് ഉണ്ടാക്കിയാൽ ആളുകൾ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യുമോ?'), ('V', 'V', 'നേഹേ, ദിവസവും ആവശ്യമുള്ള സേവനമാണെങ്കിൽ മാത്രം ആളുകൾ ഫോണിൽ ആപ്പ് വയ്ക്കും.'), ('A', 'A', 'അപ്പോ ഇടക്ക് മാത്രം വാങ്ങുന്നവർക്കോ?'), ('V', 'wide', 'അവർക്ക് ഇൻസ്റ്റാൾ ചെയ്യാതെ ഉപയോഗിക്കാൻ പറ്റുന്ന വെബ്സൈറ്റ് ആണ് നല്ലത്.'), ('V', 'V', 'കസ്റ്റമറുടെ ഉപയോഗം അനുസരിച്ചാണ് ആപ്പ് വേണോ എന്ന് തീരുമാനിക്കേണ്ടത്.'), ('A', 'wide', 'എന്നാൽ ആദ്യം വെബ്സൈറ്റ് റെഡിയാക്കാം.')],
 'ഉപയോഗം നോക്കി മാത്രം\nആപ്പ് പ്ലാൻ ചെയ്യൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഡെലിവറി ബിസിനസിന് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ? കസ്റ്റമറുടെ ആവശ്യത്തിന് അനുസരിച്ച് മാത്രം തീരുമാനിക്കൂ. കൂടുതൽ അറിയാൻ ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Should you build an app or website for your delivery business? Decide based on customer habits. Comment APP to learn more.',
 cap_mg='Delivery business-in app venamo website mathiyo? Customer-ude aavashyam nokki theerumanikku. Kooduthal ariyan APP enn comment cheyyu.')

duo('apd101', 'nri_business', 'A', 'gulfoffice', 'പ്ലേ സ്റ്റോറിൽ ആപ്പ് എങ്ങനെ നൽകാം?', [('A', 'wide', 'ആസിഫേ, ആൻഡ്രോയിഡ് ആപ്പ് പ്ലേ സ്റ്റോറിൽ ഇടാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഷഹാനേ, ഗൂഗിൾ പ്ലേയിൽ ഡെവലപ്പർ രജിസ്ട്രേഷൻ പൂർത്തിയാക്കണം.'), ('A', 'A', 'ഐഫോൺ ആപ്പ് ആണെങ്കിലോ?'), ('V', 'wide', 'ആപ്പിൾ സ്റ്റോറിന് ആപ്പിൽ വർഷത്തിൽ അംഗത്വം വേണം.'), ('V', 'V', 'രണ്ട് സ്റ്റോറുകളും ആപ്പ് പരിശോധിച്ച് ഉറപ്പുവരുത്തിയ ശേഷമേ ലൈവ് ആക്കൂ.'), ('A', 'wide', 'എന്നാൽ ഈ രജിസ്ട്രേഷൻ കാര്യങ്ങൾ ആദ്യം ചെയ്യാം.')],
 'സ്റ്റോർ നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോറിലും ആപ്പ് സ്റ്റോറിലും ആപ്പ് പബ്ലിഷ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കൂടുതൽ വിവരങ്ങൾക്ക് ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Here is what you need to publish an app on Google Play and Apple App Store. Comment APP to know more.',
 cap_mg='Play Store-ilum App Store-ilum app publish cheyyumbol shraddhikkenda karyangal. Kooduthal vivarangalkk APP enn comment cheyyu.')

duo('apd103', 'institute', 'A', 'classroom', 'ആപ്പ് എല്ലാവർക്കും ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഇൻസ്റ്റിറ്റ്യൂട്ടിന് വിദ്യാർത്ഥികൾക്കായി ആപ്പ് തന്നെ വേണമെന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ദിവസവും നോട്ടിഫിക്കേഷനുകളും ക്ലാസുകളും ഉണ്ടെങ്കിൽ ആപ്പ് നല്ലതാണ്.'), ('A', 'A', 'വെറുതെ വിവരങ്ങൾ അറിയാൻ മാത്രമാണെങ്കിലോ?'), ('V', 'wide', 'എന്നാൽ സാധാരണ വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ ഉപയോഗിക്കുന്നതാണ് എളുപ്പം.'), ('V', 'V', 'കസ്റ്റമറുടെ സൗകര്യം നോക്കി വേണം ആപ്പ് നിർമ്മിക്കാൻ.'), ('A', 'wide', 'ഞാൻ പോർട്ടൽ വെബ്സൈറ്റ് ആയി തുടങ്ങാം.')],
 'ആവശ്യം നോക്കി\nസാങ്കേതികവിദ്യ തിരഞ്ഞെടുക്കൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ആപ്പ് വേണോ വെബ്സൈറ്റ് വേണോ എന്ന് എങ്ങനെ തീരുമാനിക്കാം? കൂടുതൽ വിവരങ്ങൾക്ക് ആപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to decide between an app and a website for your institution. Comment APP to learn more.',
 cap_mg='Ningalude institute-in app venamo website venamo enn engane theerumanikkam? Kooduthal vivarangalkk APP enn comment cheyyu.')

duo('apd104', 'delivery_business', 'A', 'teashop', 'ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഇതറിയേണ്ടേ?', [('A', 'wide', 'വിഷ്ണൂ, സുഹൃത്ത് പുതിയ ഷോപ്പ് തുടങ്ങുന്നു, ആപ്പ് ചെയ്യണം എന്ന് പറയുന്നു.'), ('V', 'V', 'അനൂ, തുടക്കത്തിൽ ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ എന്ന് ആദ്യം ആലോചിക്കണം.'), ('A', 'A', 'രണ്ടും തമ്മിൽ വലിയ വ്യത്യാസമുണ്ടോ?'), ('V', 'wide', 'ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യിക്കാൻ കസ്റ്റമർക്ക് പ്രത്യേക കാരണം വേണം.'), ('V', 'V', 'സ്റ്റോറുകളിൽ ഇടാനുള്ള നടപടികളും അപ്ഡേറ്റുകളും മുൻകൂട്ടി മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഈ വീഡിയോ ഞാൻ അവന് അയച്ചുകൊടുക്കാം.')],
 'ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='പുതിയ കടയോ ബിസിനസോ തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ.',
 cap_en='Planning to start a new shop? Send this video to a friend who is starting a business.',
 cap_mg='Puthiya kadayo business-o thodangan aagrahikkunna koottukaran ee video ayachukodukku.')
