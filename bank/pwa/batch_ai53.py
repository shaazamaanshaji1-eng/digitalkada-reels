# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd220', 'startup', 'B', 'office', 'ഐഫോണിൽ പിഡബ്ല്യുഎ സപ്പോർട്ട് ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ഐഫോൺ ഉപയോഗിക്കുന്നവർക്ക് പിഡബ്ല്യുഎ വർക്ക് ചെയ്യുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, ഐഫോണിലും ഹോം സ്ക്രീനിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'നോട്ടിഫിക്കേഷൻ അയക്കാൻ പറ്റുമോ അതിൽ?'), ('V', 'wide', 'ഐഒഎസ് പുതിയ വേർഷനുകളിൽ വെബ് പുഷ് നോട്ടിഫിക്കേഷൻ കിട്ടും.'), ('V', 'V', 'ഒരു വെബ്സൈറ്റ് കോഡ് കൊണ്ട് ആൻഡ്രോയിഡിലും ഐഫോണിലും നടക്കും.'), ('A', 'wide', 'രണ്ടിനും വേറെ വേറെ ആപ്പ് ഉണ്ടാക്കണ്ടല്ലോ!')],
 'ഐഫോണിലും ആൻഡ്രോയിഡിലും\nഒരൊറ്റ വെബ്സൈറ്റ് മതി', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഐഫോണിലും ആൻഡ്രോയിഡിലും ഒരുപോലെ പ്രവർത്തിക്കുന്ന പിഡബ്ല്യുഎ വെബ്സൈറ്റുകൾ എളുപ്പത്തിൽ ഉണ്ടാക്കാം. നോട്ടിഫിക്കേഷൻ വരെ അയക്കാം. നിങ്ങളുടെ വെബ്സൈറ്റ് ആപ്പ് പോലെയാക്കണോ?',
 cap_en='PWAs work seamlessly on both iPhones and Android devices with push notification support on modern iOS versions. Want to turn your website into a PWA?',
 cap_mg='iPhone-ilum Android-ilum PWA nannayi work cheyyum. Ningalude website PWA aakkano?')

duo('pwd221', 'service_business', 'A', 'hotellobby', 'നെറ്റ് പോയാലും വെബ്സൈറ്റ് ഓപ്പൺ ആകുമോ?', [('A', 'wide', 'ജെയ്സൺ, ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലെങ്കിലും പിഡബ്ല്യുഎ വെബ്സൈറ്റ് തുറക്കുമോ?'), ('V', 'V', 'നീതൂ, സേവ് ചെയ്തു വെച്ച വിവരങ്ങൾ ഓഫ്\u200cലൈനിലും കാണാൻ പറ്റും.'), ('A', 'A', 'അതെങ്ങനെയാണ് സാധ്യമാകുന്നത്?'), ('V', 'wide', 'കമ്പൂട്ടറിലും ഫോണിലും ആവശ്യമായ ഡാറ്റ ക്യാഷ് ചെയ്തു വെക്കും.'), ('V', 'V', 'അതുകൊണ്ട് നെറ്റ് ഇല്ലെങ്കിലും ആപ്പ് പോലെ പ്രവർത്തിക്കും.'), ('A', 'wide', 'കസ്റ്റമർക്ക് നെറ്റ് പ്രശ്നം വന്നാലും വിവരങ്ങൾ കാണാമല്ലോ!')],
 'ഇന്റർനെറ്റ് ഇല്ലെങ്കിലും\nവിവരങ്ങൾ ഓഫ്\u200cലൈനിൽ കാണാം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ലഭ്യമല്ലാത്ത സമയത്തും പ്രധാന വിവരങ്ങൾ കാണിക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. ഓഫ്\u200cലൈൻ വർക്കിംഗ് എങ്ങനെ വേണമെന്ന് പ്ലാൻ ചെയ്യാം. നിങ്ങളുടെ സേവനങ്ങൾക്ക് ഇത് വേണോ?',
 cap_en='PWAs allow users to view cached content even without an active internet connection. Plan your website smart. Do you need offline access for your site?',
 cap_mg='Net illെങ്കിലും PWA website-il data kaanaam. Ningalude service-nu ithu avashyamundo?')
