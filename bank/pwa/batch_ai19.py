# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd068', 'small_shop', 'B', 'shop', 'പ്ലേസ്റ്റോർ അപ്\u200cലോഡ് വേണമെന്നില്ല\nഈ ആപ്പ് ടൈപ്പ് എന്താണ്?', [('A', 'wide', 'സുരേഷേ, ചെറിയൊരു ഷോപ്പിംഗ് വെബ്\u200cസൈറ്റിന് ആപ്പ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'V', 'ബിനൂ, പിഡബ്ല്യുഎ ചെയ്താൽ ബ്രൗസറിൽ നിന്ന് തന്നെ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ പ്ലേസ്റ്റോറിൽ ഇടേണ്ടതില്ലേ?'), ('V', 'wide', 'ഇല്ല, പ്ലേസ്റ്റോർ അപ്\u200cലോഡ് ഇല്ലാതെ ഫോൺ സ്ക്രീനിലേക്ക് മാറ്റാം.'), ('V', 'V', 'ഒരു വെബ്\u200cസൈറ്റ് കോഡ് കൊണ്ട് ആൻഡ്രോയിഡിലും ഐഫോണിലും കിട്ടും.'), ('A', 'wide', 'എങ്കിൽ കടയിലേക്ക് ഇത് മതിയല്ലോ.')],
 'ആപ്പ് പ്ലേസ്റ്റോറിൽ ഇടേണ്ട\nപിഡബ്ല്യുഎ മാത്രം മതി', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റ് ആപ്പ് പോലെ ഉപഭോക്താക്കൾക്ക് ഫോൺ സ്ക്രീനിൽ നൽകാൻ പിഡബ്ല്യുഎ സഹായിക്കും. പ്ലേസ്റ്റോർ അപ്പ്രൂവൽ ഇല്ലാതെ ബ്രൗസറിൽ നിന്ന് ഫോണിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം. കൂടുതൽ വിവരങ്ങൾക്ക് അറിയേണ്ടത് ചോദിക്കൂ. നിങ്ങളുടെ ബിസിനസിന് ആപ്പ് വേണോ?',
 cap_en='Learn how Progressive Web Apps allow users to install your website as an app directly from the browser without store approvals. Works seamlessly across phone devices. Share this with small shop owners. Do you need a PWA?',
 cap_mg='Ningalude business website app pole customer-ku phone-il nalkaan PWA sahayeekkum. Play Store illaathe browser-il ninnu install cheyyaam. Ningalude business-nu PWA venamo?')

duo('pwd069', 'service_business', 'A', 'office', 'ഐഫോണിൽ നോട്ടിഫിക്കേഷൻ അയക്കാമോ?\nപിഡബ്ല്യുഎ മാജിക് അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, സർവീസ് ബുക്കിംഗിന് വെബ്\u200cസൈറ്റിലൂടെ നോട്ടിഫിക്കേഷൻ വരുമോ?'), ('V', 'V', 'നേഹേ, ഫോൺ സ്ക്രീനിൽ ഇൻസ്റ്റാൾ ചെയ്ത പിഡബ്ല്യുഎ വഴി നോട്ടിഫിക്കേഷൻ അയക്കാം.'), ('A', 'A', 'ഐഫോൺ ഉപയോഗിക്കുന്നവർക്ക് ഇത് ലഭിക്കുമോ?'), ('V', 'wide', 'ഐഒഎസ് പതിനാറ് പോയിന്റ് നാല് മുതൽ ഈ വെബ് പുഷ് കിട്ടും.'), ('V', 'V', 'ആൻഡ്രോയിഡിലും ഐഫോണിലും ഒരേപോലെ മെസ്സേജ് വിടാം.'), ('A', 'wide', 'എന്നാൽ വേറെ ആപ്പ് ചെയ്യേണ്ടതില്ല.')],
 'ഐഫോണിലും പുഷ് നോട്ടിഫിക്കേഷൻ\nപിഡബ്ല്യുഎ ഉപയോഗിക്കൂ', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഐഫോൺ ഉപഭോക്താക്കൾക്കും പിഡബ്ല്യുഎ വഴി വെബ് പുഷ് നോട്ടിഫിക്കേഷൻ അയക്കാൻ സാധിക്കും. വെബ്സൈറ്റ് വഴി കസ്റ്റമറുമായി നേരിട്ട് ആശയവിനിമയം നടത്താം. കേരളത്തിലെ സംരംഭകർക്ക് സഹായകരമായ ടെക് വിവരങ്ങൾ അറിയുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='PWA supports web push notifications on iOS from version 16.4 onwards alongside Android. Stay connected with your service clients without building separate native apps. Drop a comment for more tech tips. Need notifications for clients?',
 cap_mg='iPhone-ilum PWA vazhi push notification ayakkaam. Web notification vazhi client connect aakaam. Business tech ariyaan comment cheyyoo. Ninnalkku push notification venamo?')

duo('pwd070', 'small_shop', 'A', 'teashop', 'ഹെവി ഫീച്ചറുകൾക്ക് ആപ്പ് വേണോ?\nപിഡബ്ല്യുഎ മാത്രം മതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, എല്ലാ ബിസിനസിനും പിഡബ്ല്യുഎ മാത്രം മതിയാകുമോ?'), ('V', 'V', 'അനൂ, തുടക്കത്തിൽ മതിയെങ്കിലും ഹെവി ഫോൺ ഫീച്ചറുകൾക്ക് നേറ്റീവ് വേണം.'), ('A', 'A', 'അപ്പോൾ ക്യാമറയും ലൊക്കേഷനും വലിയ തോതിൽ വേണ്ടിവന്നാലോ?'), ('V', 'wide', 'ഫോണിന്റെ ആഴത്തിലുള്ള ഹാർഡ്\u200cവെയർ ഉപയോഗത്തിന് ആപ്പ് തന്നെയാണ് നല്ലത്.'), ('V', 'V', 'ആവശ്യം എന്താണെന്ന് മനസ്സിലാക്കി വേണം തിരഞ്ഞെടുക്കാൻ.'), ('A', 'wide', 'ആവശ്യം നോക്കി ബിസിനസ് പ്ലാൻ ചെയ്യാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='സാധാരണ ഡിജിറ്റൽ ഷോപ്പുകൾക്ക് പിഡബ്ല്യുഎ മതിയാകും. എന്നാൽ ഫോൺ ഹാർഡ്\u200cവെയർ കൂടുതൽ ഉപയോഗിക്കുന്ന ഹെവി ഫീച്ചറുകൾക്ക് നേറ്റീവ് ആപ്പ് തന്നെ വേണ്ടിവരും. ഈ വിവരങ്ങൾ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='While PWAs cover most web and notification needs, complex apps requiring deep hardware integration still need native app builds. Send this to a friend starting a shop.',
 cap_mg='Saadhaaranamaya business-inayi PWA mathiyaakum. Ennaal heavy hardware features-nu native app venam. Eethu venam ennariyaan ee video shop thudangunna kootukaaranu ayakkanam.')

