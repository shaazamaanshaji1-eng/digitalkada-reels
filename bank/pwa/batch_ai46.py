# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd182', 'small_shop', 'A', 'shop', 'PWA എന്നാൽ എന്താണ്?\nവ്യത്യാസം അറിയാം', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റും ആപ്പും തമ്മിൽ എന്താണ് ഈ പിഡബ്ല്യുഎ വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, സാധാരണ വെബ്സൈറ്റ് ബ്രൗസറിലാണ് തുറക്കുക.'), ('V', 'V', 'എന്നാൽ പിഡബ്ല്യുഎ ഫോൺ സ്ക്രീനിൽ ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'wide', 'അപ്പോൾ പ്ലേ സ്റ്റോറിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യേണ്ടേ?'), ('V', 'V', 'വേണ്ട, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് സ്ക്രീനിലേക്ക് മാറ്റാം.'), ('A', 'wide', 'മനസ്സിലായി, ഫോൺ മെമ്മറിയും കുറച്ചു മതിയാകും അല്ലേ.')],
 'വെബ്സൈറ്റും ആപ്പും\nഒന്നിൽ കിട്ടും', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റും ആപ്പും തമ്മിലുള്ള വ്യത്യാസം അറിയണോ? പിഡബ്ല്യുഎ വഴി ബ്രൗസറിൽ നിന്ന് ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാം. നിങ്ങളുടെ ബിസിനസിന് ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='Want to know the difference between a website and PWA? PWA can be installed like an app directly from the browser. Does your business need one?',
 cap_mg='Website-um PWA-um thammilulla vyathyaasam ariyo? PWA browser-il ninnu app pole install cheyyaam. Ningalude business-nu ithu aavashyamundo?')

duo('pwd184', 'restaurant', 'B', 'teashop', 'iPhone-ൽ PWA\nവർക്ക് ചെയ്യുമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഐഫോൺ ഉപയോഗിക്കുന്നവർക്ക് പിഡബ്ല്യുഎ വർക്ക് ചെയ്യുമോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, ഹോം സ്ക്രീനിലേക്ക് ആഡ് ചെയ്യാൻ സാധിക്കും.'), ('A', 'A', 'അതിൽ നോട്ടിഫിക്കേഷനുകൾ അയക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ഐഒഎസ് പതിനാറ് പോയിന്റ് നാല് മുതൽ വെബ് പുഷ് നോട്ടിഫിക്കേഷൻ വരും.'), ('V', 'V', 'ആൻഡ്രോയിഡിലും ഐഫോണിലും ഒരേ വെബ്സൈറ്റ് ഉപയോഗിക്കാം.'), ('A', 'wide', 'എന്നാൽ പിന്നെ ഐഫോൺ ഉപഭോക്താക്കളെ ഓർത്ത് പേടിക്കണ്ട.')],
 'ഐഫോണിലും ഇനി\nസുഗമമായി പ്രവർത്തിക്കും', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഐഫോണിലും പിഡബ്ല്യുഎ നന്നായി പ്രവർത്തിക്കും. പുതിയ അപ്ഡേറ്റുകൾ വഴി നോട്ടിഫിക്കേഷനുകളും സാധ്യമാണ്. ഐഫോൺ ഉപഭോക്താക്കൾക്കായി ഇത് ഉപയോഗിക്കൂ.',
 cap_en='PWA works smoothly on iPhones too. Web push notifications are supported on updated versions. Make sure your business reaches all users.',
 cap_mg='iPhone-il PWA nannaayi work cheyyumo? Puthiya updates vazhi notifications sadhyamaanu. Ee info ningalkku upakaaramo?')

duo('pwd185', 'institute', 'A', 'classroom', 'നെറ്റ് പോയാലും\nവിവരങ്ങൾ കാണാമോ?', [('A', 'wide', 'ആദർശേ, ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലെങ്കിലും പിഡബ്ല്യുഎ പ്രവർത്തിക്കുമോ?'), ('V', 'V', 'നിമ്മീ, ഭാഗികമായി ഓഫ്\u200cലൈൻ ആയി വിവരങ്ങൾ കാണിക്കാൻ സാധിക്കും.'), ('A', 'A', 'അതെങ്ങനെയാണ് സാധ്യമാകുന്നത്?'), ('V', 'wide', 'മുമ്പ് തുറന്ന പേജുകൾ ബ്രൗസർ സേവ് ചെയ്തു വെക്കും.'), ('V', 'V', 'വീണ്ടും നെറ്റ് വരുമ്പോൾ പുതിയ ഡാറ്റ ലോഡ് ആകും.'), ('A', 'wide', 'പഠന ആവശ്യങ്ങൾക്ക് ഇത് വളരെ ഉപകാരപ്പെടും.')],
 'ഓഫ്\u200cലൈനിലും വിവരങ്ങൾ\nകൈയെത്തും ദൂരത്ത്', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഇന്റർനെറ്റ് കുറവുള്ളപ്പോഴും പിഡബ്ല്യുഎ വഴി വിവരങ്ങൾ കാണാൻ കഴിയും. വെബ് പേജുകൾ ഓഫ്\u200cലൈനിൽ ലഭിക്കാൻ പിഡബ്ല്യുഎ ഉപയോഗിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Access content even with low connection using PWA offline capabilities. It saves previously loaded pages easily. Share your thoughts below.',
 cap_mg='Internet illenkilum PWA work cheyyumo? Bhagikamaayi offline aayi vivarangal kaanam. Eathaanu ningalude duda?')

duo('pwt186', 'service_business', 'A', 'gulfoffice', '3 കാര്യം: PWA\nചെയ്യും മുൻപ് അറിയാൻ', [('A', 'wide', 'ആസിഫേ, പിഡബ്ല്യുഎ ഉണ്ടാക്കും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഷഹാനേ, ഒന്നാമതായി, ഫോൺ ഫീച്ചറുകൾ എത്രത്തോളം വേണം എന്ന് തീരുമാനിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഐഫോണിലും ആൻഡ്രോയിഡിലും നോട്ടിഫിക്കേഷൻ ആവശ്യമുണ്ടോ എന്ന് നോക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, ഹോസ്റ്റിംഗ് വ്യവസ്ഥകൾ കൃത്യമായി മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഓർത്തു വെച്ച് പ്ലാൻ ചെയ്യാം.')],
 'കൃത്യമായി മനസ്സിലാക്കി\nപ്രൊജക്റ്റ് തുടങ്ങൂ', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='പിഡബ്ല്യുഎ നിർമ്മിക്കുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. ആവശ്യങ്ങൾ അനുസരിച്ച് മാത്രം സാങ്കേതികവിദ്യ തിരഞ്ഞെടുക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 important things to know before building a PWA. Choose technology wisely according to your scope. Comment your questions below.',
 cap_mg='PWA cheyyum munpu ariyenda 3 karyangal. Ningalude business aavashyangal fully check cheyyoo. Doubts undo?')

