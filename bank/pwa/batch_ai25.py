# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd093', 'small_shop', 'A', 'shop', 'ഇൻസ്റ്റാൾ ചെയ്യാൻ പ്ലേ സ്റ്റോർ\nമാത്രം മതിയോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ ഷോപ്പിന്റെ വെബ്സൈറ്റ് പ്ലേ സ്റ്റോറിൽ പോകാതെ ഇൻസ്റ്റാൾ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ഇതിനെയാണ് പിഡബ്ല്യുഎ എന്ന് പറയുന്നത്.'), ('A', 'A', 'അപ്പോൾ ഇത് ആപ്പ് പോലെ ഹോം സ്ക്രീനിൽ വരുമോ?'), ('V', 'wide', 'വരും, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഫോണിലേക്ക് ആഡ് ചെയ്യാം.'), ('V', 'V', 'പ്ലേ സ്റ്റോറിന്റെ അനുമതി ഒന്നും ഇതിന് ആവശ്യമില്ല.'), ('A', 'wide', 'അത് കൊള്ളാം, അപ്ഡേറ്റ് ചെയ്യാനും എളുപ്പമായിരിക്കുമല്ലോ.')],
 'പ്ലേ സ്റ്റോർ ഇല്ലാതെ\nആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിന്റെ വെബ്സൈറ്റ് പ്ലേ സ്റ്റോറിൽ പോകാതെ തന്നെ കസ്റ്റമേഴ്സിന്റെ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യിക്കാം. പിഡബ്ല്യുഎ സംവിധാനം ഇതിനായി ഉപയോഗിക്കാം. ഇത്തരം ടെക് അറിവുകൾക്കായി ഡിജിറ്റൽ കട ഫോളോ ചെയ്യൂ.',
 cap_en="You can install your shop's website on customers' phones without going to the Play Store using PWA technology. This makes app installation easy. Follow Digital Kada for more tech insights.",
 cap_mg='Nangalude shopinte website Play Store illathe thanne install cheyyaam. PWA upayogichu ithu sadhyamaanu. Kooduthal tech arivukalkkayi Digital Kada follow cheyyoo.')

duo('pwd094', 'restaurant', 'B', 'cafe', 'നെറ്റ് പോയാലും മെനു\nകാണാൻ പറ്റുമോ?', [('A', 'wide', 'റോഷാ, നമ്മുടെ റെസ്റ്റോറന്റിൽ റേഞ്ച് കുറവാണ്, വെബ്സൈറ്റ് ഓഫ്\u200cലൈനിൽ വർക്ക് ചെയ്യുമോ?'), ('V', 'V', 'ആൽവിനേ, പിഡബ്ല്യുഎ ആണെങ്കിൽ നെറ്റ് ഇല്ലെങ്കിലും ചില പേജുകൾ കാണാൻ പറ്റും.'), ('A', 'A', 'അതെങ്ങനെയാ സാധിക്കുക?'), ('V', 'wide', 'ഫോണിലെ ബ്രൗസർ ഡാറ്റ സേവ് ചെയ്യുന്നത് കൊണ്ടാണ് ഇത് നടക്കുന്നത്.'), ('V', 'V', 'ഓർഡർ ചെയ്യാനും മെനു നോക്കാനും ഇത് വളരെ ഉപകരിക്കും.'), ('A', 'wide', 'കസ്റ്റമേഴ്സിന് ഇത് വലിയ ഉപകാരമായിരിക്കും.')],
 'ഇന്റർനെറ്റ് ഇല്ലാതെയും\nവിവരങ്ങൾ ലഭ്യമാക്കാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='റെസ്റ്റോറന്റ് വെബ്സൈറ്റുകൾ ഓഫ്\u200cലൈനിലും പ്രവർത്തിപ്പിക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. കസ്റ്റമേഴ്സിന് നെറ്റ് ഇല്ലാത്തപ്പോഴും മെനു കാണാൻ ഇത് വഴിയൊരുക്കുന്നു. നിങ്ങളുടെ ബിസിനസ്സ് ആവശ്യങ്ങൾക്കായി ഇത് പരീക്ഷിക്കൂ.',
 cap_en='PWAs help restaurant websites work offline, allowing customers to view menus even without internet. A great feature for businesses in low-network areas. Try this for your business.',
 cap_mg='Restaurant website offline aayi work cheyyaan PWA sahayikkum. Net illathappozhum menu kaanan ithu vazhiyorukkum. Ningalude business avashyangalkkayi ithu pareekshikkoo.')

