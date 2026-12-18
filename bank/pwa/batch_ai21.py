# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd079', 'institute', 'B', 'classroom', 'ഓഫ്\u200cലൈനിൽ വെബ് പേജ് പ്രവർത്തിക്കുമോ?', [('A', 'wide', 'ആദർശേ, ഇന്റർനെറ്റ് റേഞ്ച് കുറവുള്ള സ്ഥലങ്ങളിൽ വിദ്യാർത്ഥികൾക്ക് പഠന വിവരങ്ങൾ കിട്ടുമോ?'), ('V', 'V', 'നിമ്മീ, പിഡബ്ല്യുഎ സാങ്കേതികവിദ്യ ഉള്ള വെബ്സൈറ്റ് ആണെങ്കിൽ ഭാഗികമായി പ്രവർത്തിക്കും.'), ('A', 'A', 'നെറ്റ് ഇല്ലെങ്കിലും ഓപ്പൺ ആകുമോ?'), ('V', 'wide', 'മുൻപ് ലോഡ് ചെയ്ത പേജുകളും വിവരങ്ങളും നെറ്റ് ഇല്ലാതെയും കാണാം.'), ('V', 'V', 'വീണ്ടും നെറ്റ് വരുമ്പോൾ പുതിയ മാറ്റങ്ങൾ താനേ അപ്ഡേറ്റ് ആവുകയും ചെയ്യും.'), ('A', 'wide', 'വിദ്യാർത്ഥികൾക്ക് ഇത് വളരെ ഉപകാരപ്പെടും.')],
 'നെറ്റ് ഇല്ലാതെയും\nപേജുകൾ കാണാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലാത്ത സമയത്തും പിഡബ്ല്യുഎ വെബ്സൈറ്റുകളിലെ വിവരങ്ങൾ ഫോണിൽ കാണാൻ സാധിക്കും. കോഴ്സ് വിവരങ്ങളും മെറ്റീരിയലുകളും നൽകാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='PWA enables websites to load cached content even when the user is offline. It ensures uninterrupted access to essential business information. Have you tried this?',
 cap_mg='Internet connection illaatha samayathum PWA website-ile vivarangal phone-il kaanaam. Course details nalkaan ithu sahaayikkum. Ningalude institute-il ithu upayogikkunundoo?')

duo('pwt081', 'startup', 'A', 'office', '3 കാര്യം: പിഡബ്ല്യുഎ ചെയ്യും മുൻപ്', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പിനായി പിഡബ്ല്യുഎ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ആദ്യം വെബ്സൈറ്റിൽ എന്തൊക്കെ വിവരങ്ങളാണ് ഓഫ്\u200cലൈനിൽ ലഭിക്കേണ്ടതെന്ന് തീരുമാനിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഐഫോണിലും ആൻഡ്രോയിഡിലും ഹോം സ്ക്രീനിൽ വരുന്ന ഐക്കൺ കൃത്യമായി സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'മൂന്നാമതായി, ഉപഭോക്താക്കൾക്ക് വരാനുള്ള പുഷ് നോട്ടിഫിക്കേഷൻ കൃത്യമായി ക്രമീകരിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെച്ച് ഡിസൈൻ ചെയ്യാം.')],
 'കൃത്യമായ പ്ലാനിങ്\nനല്ല പിഡബ്ല്യുഎ നൽകും', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='പിഡബ്ല്യുഎ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഓഫ്\u200cലൈൻ ആക്സസ്, സ്ക്രീൻ ഐക്കൺ, പുഷ് നോട്ടിഫിക്കേഷൻ എന്നിവ ശരിയായി പ്ലാൻ ചെയ്യണം. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to decide before building a PWA for your business. Plan offline content, app icons, and web push features properly. Comment PWA to know more.',
 cap_mg='PWA cheyyumbol shraddhikkenda 3 pradhaana kaaryangal. Offline access, screen icon, push notification enniva krithyamaayi plan cheyyanam. Kooduthal ariyaan comment cheyyoo.')

