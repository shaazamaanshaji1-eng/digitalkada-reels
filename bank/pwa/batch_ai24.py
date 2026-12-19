# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd090', 'restaurant', 'A', 'cafe', 'നെറ്റ് പോയാൽ ഫോണിൽ പേജ് തുറക്കുമോ?', [('A', 'wide', 'റോഷാ, റെസ്റ്റോറന്റിൽ ആളുകൾ വരുമ്പോൾ നെറ്റ് പതുക്കെയായാൽ ഡിജിറ്റൽ മെനു ഓപ്പൺ ആകാൻ വൈകുന്നു.'), ('V', 'V', 'ആൽവിനേ, നിങ്ങളുടെ മെനു പിഡബ്ല്യുഎ സാങ്കേതികവിദ്യയിൽ ഡിസൈൻ ചെയ്താൽ ഈ പ്രശ്നം മാറിക്കിട്ടും.'), ('A', 'A', 'നെറ്റ് ഓഫായാലും പേജ് കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും. ഓഫ്\u200cലൈൻ സപ്പോർട്ട് ഉള്ളതുകൊണ്ട് മുൻപ് ഓപ്പൺ ചെയ്ത വിവരങ്ങൾ നെറ്റ് ഇല്ലെങ്കിലും കാണാം.'), ('V', 'V', 'നോട്ടിഫിക്കേഷൻ അയക്കാനും ഇതുകൊണ്ട് സാധിക്കും. കസ്റ്റമർക്ക് വേഗത്തിൽ കാര്യങ്ങൾ കിട്ടും.'), ('A', 'wide', 'എന്നാൽ പുതിയ മെനു പേജ് ഈ രീതിയിലേക്ക് മാറ്റണം.')],
 'ഓഫ്\u200cലൈനിലും പേജ്\nപ്രവർത്തിക്കും.', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='നെറ്റ് വർക്ക് പ്രശ്നം ഉള്ളപ്പോഴും വെബ്സൈറ്റ് വിവരങ്ങൾ ലഭ്യമാക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്ത് ഉപയോഗിക്കാം. നിങ്ങളുടെ റസ്റ്റോറന്റിൽ ഈ രീതി സൗകര്യമല്ലേ?',
 cap_en='PWA enables websites to work even with poor internet connection. Customers can easily view cached details offline. Would this help your business?',
 cap_mg='Net illengilum website details kaanan PWA sahayikkum. App pole phone-il use cheyyam. Ee feature upayogamayille?')

duo('pwd092', 'institute', 'B', 'classroom', 'സ്റ്റോർ അനുമതി ഇല്ലാതെ ആപ്പ് കിട്ടുമോ?', [('A', 'wide', 'ആദർശേ, ഇൻസ്റ്റിറ്റ്യൂട്ടിലെ കുട്ടികൾക്ക് ലോഗിൻ ചെയ്യാൻ ആപ്പ് വേണം, പക്ഷെ പ്ലേ സ്റ്റോറിൽ ഇടാൻ വൈകും.'), ('V', 'V', 'നിമ്മീ, അതിന് പ്ലേ സ്റ്റോർ അപ്രൂവലിനായി കാത്തിരിക്കേണ്ട. പിഡബ്ല്യുഎ ഉണ്ടാക്കിയാൽ നേരിട്ട് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'വിദ്യാർത്ഥികൾക്ക് ഇത് ഉപയോഗിക്കാൻ എളുപ്പമായിരിക്കുമോ?'), ('V', 'wide', 'അതെ, ലിങ്ക് തുറന്ന് ഒറ്റ ക്ലിക്കിൽ ഫോൺ ഹോം സ്ക്രീനിലേക്ക് സേവ് ചെയ്യാം.'), ('V', 'V', 'ഫോൺ സ്റ്റോറേജ് അധികം ഉപയോഗിക്കാതെ തന്നെ വേഗത്തിൽ ലോഡ് ആവുകയും ചെയ്യും.'), ('A', 'wide', 'എന്നാൽ പുതിയ പോർട്ടൽ ഇതേ രീതിയിൽ തയ്യാറാക്കാം.')],
 'അപ്രൂവൽ ഇല്ലാതെ\nഡയറക്ട് ഇൻസ്റ്റാൾ.', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോറിലോ ആപ്പ് സ്റ്റോറിലോ ഇടാതെ തന്നെ ഫോൺ സ്ക്രീനിലേക്ക് ആപ്പ് നൽകാൻ പിഡബ്ല്യുഎ വഴി സാധിക്കും. ബിസിനസ് പോർട്ടലുകൾക്ക് ഇത് വളരെ എളുപ്പമാണ്. ഇത് ഉപയോഗപ്രദമല്ലേ?',
 cap_en='PWA lets users install your web portal directly to their phone screen without app store approvals. Is your portal PWA enabled?',
 cap_mg='Play Store approval illathe app pole install cheyyam PWA vazhi. Ee saunkaryam Ningalude business-nu vendey?')
