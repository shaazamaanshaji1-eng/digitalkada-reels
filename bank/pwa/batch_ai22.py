# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd082', 'small_shop', 'B', 'shop', 'വെബ്സൈറ്റ് ആപ്പ് പോലെ\nഹോം സ്ക്രീനിൽ വയ്ക്കാനോ?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമേഴ്സ് എപ്പോഴും വെബ്സൈറ്റ് അഡ്രസ്സ് ടൈപ്പ് ചെയ്യുന്നത് പാടാണ് എന്ന് പറയുന്നു.'), ('V', 'V', 'ബിനൂ, അതിന് ലിങ്ക് വഴി കയറുമ്പോൾ തന്നെ ഫോൺ ഹോം സ്ക്രീനിലേക്ക് ആഡ് ചെയ്യാമല്ലോ.'), ('A', 'A', 'അപ്പോൾ ഇത് പ്ലേ സ്റ്റോറിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'വേണ്ട, ബ്രൗസറിൽ നിന്ന് തന്നെ ആപ്പ് പോലെ ഫോണിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'ഇതിനെയാണ് പിഡബ്ല്യുഎ എന്ന് പറയുന്നത്. സാധാരണ വെബ്സൈറ്റ് പോലെ തുറക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ ഇത് എന്റെ കടയിലെ വരുന്നവർക്ക് എളുപ്പമാകും.')],
 'ബ്രൗസറിൽ നിന്ന്\nഹോം സ്ക്രീനിലേക്ക് ആക്കാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റുകൾ എളുപ്പത്തിൽ ഫോൺ ഹോം സ്ക്രീനിൽ ആക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. പ്ലേ സ്റ്റോറിൽ പോകാതെ തന്നെ ആപ്പ് പോലെ ഉപയോഗിക്കാം. നിങ്ങളുടെ ബിസിനസിന് ഇത് വേണോ?',
 cap_en='Learn how Progressive Web Apps allow users to add websites to their home screen without Play Store download. Is this right for your business?',
 cap_mg='Website app pole phone home screen-il vെയ്ക്കാൻ PWA സഹായിക്കും. Play Store download വേണ്ട. Njangalod choohikkaam.')

duo('pwd083', 'restaurant', 'A', 'cafe', 'നെറ്റ് പോയാലും വെബ്സൈറ്റിലെ\nവിവരങ്ങൾ കാണാൻ പറ്റുമോ?', [('A', 'wide', 'റോഷാ, റെസ്റ്റോറന്റിൽ വൈഫൈ കട്ടായാൽ മെനു കാണാൻ പറ്റില്ലെന്ന് കസ്റ്റമർ പറഞ്ഞു.'), ('V', 'V', 'ആൽവിനേ, പിഡബ്ല്യുഎ രീതിയിൽ ചെയ്യുകയാണെങ്കിൽ നെറ്റ് ഇല്ലാതെയും ഉള്ളടക്കം കാണാം.'), ('A', 'A', 'വെബ് പേജ് നെറ്റ് ഇല്ലാതെ വർക്ക് ചെയ്യുമോ?'), ('V', 'wide', 'മുമ്പ് ഓപ്പൺ ചെയ്ത പേജുകൾ ഓഫ്\u200cലൈനിലും ലോഡ് ചെയ്യാൻ ഇതിൽ കഴിയും.'), ('V', 'V', 'കസ്റ്റമേഴ്സിന് നെറ്റ് പ്രശ്നം ഉണ്ടായാലും ഡിജിറ്റൽ മെനു തടസ്സമില്ലാതെ കിട്ടും.'), ('A', 'wide', 'ഇത് എന്റെ കഫേയ്ക്ക് വലിയ ഉപകാരമാകും.')],
 'ഓഫ്\u200cലൈനിലും കാണാം\nപിഡബ്ല്യുഎ സാങ്കേതികവിദ്യ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='നെറ്റ് വർക്ക് ഇല്ലാത്തപ്പോഴും വെബ്സൈറ്റ് പേജുകൾ ലഭ്യമാക്കാൻ പിഡബ്ല്യുഎ വഴി സാധിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് എങ്ങനെ ഉപയോഗിക്കാം എന്നറിയാൻ മെസ്സേജ് ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ ടൈപ്പ് ചെയ്യൂ.',
 cap_en='PWAs can load content even when offline. Make your digital menu accessible anytime. Connect with us to learn more.',
 cap_mg='Net illാത്തപ്പോഴും website page-ukal load cheyyaan PWA വഴി സാധിക്കും. Njangalkku message ayakkah.')

duo('pwd085', 'service_business', 'A', 'home', 'ആൻഡ്രോയിഡിനും ഐഫോണിനും\nവേറെ വേറെ ആപ്പ് വേണോ?', [('A', 'wide', 'അരുണേ, സർവീസ് ബിസിനസിന് വേണ്ടി രണ്ട് ഫോൺ പ്ലാറ്റ്\u200cഫോമിനും വേറെ ആപ്പ് ഉണ്ടാക്കണോ?'), ('V', 'V', 'സ്നേഹേ, ലളിതമായ ആവശ്യങ്ങൾക്കാണെങ്കിൽ ഒറ്റ പിഡബ്ല്യുഎ നിർമ്മിച്ചാൽ മതി.'), ('A', 'A', 'ഒരു വെബ്സൈറ്റ് ചെയ്താൽ രണ്ടിലും വർക്ക് ചെയ്യുമോ?'), ('V', 'wide', 'അതെ, കമ്പ്യൂട്ടറിലും ഫോണിലും ഒരേ കോഡ് വെച്ച് പ്രവർത്തിക്കും.'), ('V', 'V', 'സ്റ്റോറുകളുടെ അനുമതി കാത്തുനിൽക്കാതെ പെട്ടെന്ന് തന്നെ ലോഞ്ച് ചെയ്യാം.'), ('A', 'wide', 'സമയവും ജോലിയും ലാഭിക്കാൻ ഇത് നല്ലതാണല്ലോ.')],
 'ഒറ്റ പിഡബ്ല്യുഎ മതി\nഎല്ലാ ഫോണിലും കിട്ടാൻ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='കമ്പ്യൂട്ടറിലും ആൻഡ്രോയിഡിലും ഐഫോണിലും ഒരേപോലെ പ്രവർത്തിക്കുന്ന പിഡബ്ല്യുഎ ബിസിനസുകൾക്ക് വളരെ എളുപ്പമാണ്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ ഞങ്ങൾ സഹായിക്കാം.',
 cap_en='One PWA build works seamlessly across Android, iOS, and desktop browsers. Simplify your digital presence today.',
 cap_mg='Android-ilum iOS-ilum ore PWA mathiyaakum. Ithine kurichu ariyaan direct message ayakkah.')

duo('pwd086', 'institute', 'B', 'classroom', 'ഹെവി ഫീച്ചറുകൾക്ക് പിഡബ്ല്യുഎ\nമാത്രം ഉപയോഗിച്ചാൽ മതിയോ?', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ട് പോർട്ടലിന് പിഡബ്ല്യുഎ മാത്രം മതിയോ?'), ('V', 'V', 'നിമ്മീ, ക്യാമറയും ബ്ലൂടൂത്തും സങ്കീർണ്ണമായി ഉപയോഗിക്കുന്ന ആപ്പാണെങ്കിൽ അത് പോരാ.'), ('A', 'A', 'സാധാരണ പഠന ആവശ്യങ്ങൾക്ക് ഇത് പോരെ?'), ('V', 'wide', 'കോഴ്\u200cസ് വിവരങ്ങൾ കാണാനും ഫോം പൂരിപ്പിക്കാനും പിഡബ്ല്യുഎ ധാരാളമാണ്.'), ('V', 'V', 'ഫോൺ ഹാർഡ്\u200cവെയർ സപ്പോർട്ട് വേണമെങ്കിൽ മാത്രം സാധാരണ ആപ്പ് നോക്കുക.'), ('A', 'wide', 'ആവശ്യം അനുസരിച്ച് വേണം സാങ്കേതികവിദ്യ തിരഞ്ഞെടുക്കാൻ.')],
 'ആവശ്യത്തിന് അനുസരിച്ച്\nസാങ്കേതികവിദ്യ മാറ്റുക', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='എല്ലാ കാര്യങ്ങൾക്കും വലിയ ആപ്പുകൾ ആവശ്യമില്ല. ആവശ്യാനുസരണം പിഡബ്ല്യുഎയോ സാധാരണ ആപ്പോ തിരഞ്ഞെടുക്കാം. നിങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ഏതാണ് അനുയോജ്യം?',
 cap_en='Heavy hardware integration requires a native app, while general portals work great on PWA. Choose based on your actual feature needs.',
 cap_mg='Heavy features undo engil maathram native app nokkiyaal mathi. PWA-yude karyam ariyaan comment cheyyoo.')

duo('pwd087', 'small_shop', 'A', 'teashop', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഈ വഴി കൊടുക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, കൂട്ടുകാരൻ പുതിയ കട തുടങ്ങുന്നുണ്ട്, വലിയ ആപ്പ് ഉണ്ടാക്കാൻ പോകുകയാണെന്ന് പറഞ്ഞു.'), ('V', 'V', 'അനൂ, തുടക്കത്തിൽ വലിയ ചെലവുകൾ ഒഴിവാക്കാൻ പിഡബ്ല്യുഎ വെബ്സൈറ്റ് പോരെ?'), ('A', 'A', 'ആപ്പ് സ്റ്റോറിൽ ഇടാതെ ഇത് ഇൻസ്റ്റാൾ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ഉപഭോക്താക്കൾക്ക് ലിങ്ക് തുറന്ന് ഫോണിൽ സേവ് ചെയ്യാം.'), ('V', 'V', 'അപ്\u200cഡേഷനുകൾ നടത്തുമ്പോൾ യൂസർ വീണ്ടും ഡൗൺലോഡ് ചെയ്യേണ്ടതുമില്ല.'), ('A', 'wide', 'ഈ വിവരം ഞാൻ ഉടൻ അവന് അയച്ചുകൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് സാങ്കേതിക കാര്യങ്ങൾ എളുപ്പമാക്കാൻ പിഡബ്ല്യുഎ വഴി സാധിക്കും. ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='PWAs make starting out simple and flexible for new business owners. Send this video to a friend starting a shop!',
 cap_mg='Pudhiya shop thudangunna koottukaaranu ee video send cheyyoo.')

