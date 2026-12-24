# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd175', 'startup', 'A', 'home', 'ഐഫോണിൽ PWA\nകൃത്യമായി വർക്ക് ചെയ്യുമോ?', [('A', 'wide', 'അരുണേ, ആൻഡ്രോയിഡിൽ നടക്കുന്ന ഈ പിഡബ്ല്യുഎ ഐഫോണിൽ കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ഐഫോണിലും സഫാരി ബ്രൗസർ വഴി ഹോം സ്ക്രീനിൽ ആക്കാം.'), ('A', 'A', 'നോട്ടിഫിക്കേഷൻ വരാൻ ബുദ്ധിമുട്ടുണ്ടോ?'), ('V', 'wide', 'ഐഒഎസ് പതിനാറ് പോയിന്റ് നാല് മുതൽ ആഡ് ചെയ്ത പിഡബ്ല്യുഎയിൽ വെബ് പുഷ് വരും.'), ('V', 'V', 'ഓഫ്\u200cലൈനായി ചില വിവരങ്ങൾ കാണാനും ഐഫോണിൽ സാധിക്കും.'), ('A', 'wide', 'രണ്ട് ഫോണിലും നടക്കുമെന്നത് മികച്ച കാര്യമാണ്.')],
 'ഐഫോണിലും ആൻഡ്രോയിഡിലും\nഒരുപോലെ പ്രവർത്തിക്കും', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഐഫോണിലും ആൻഡ്രോയിഡിലും ഒരേപോലെ പിഡബ്ല്യുഎ പ്രവർത്തിക്കും. അപ്ഡേറ്റ് ചെയ്ത ഫോണുകളിൽ പുഷ് നോട്ടിഫിക്കേഷനും ലഭിക്കും. ഇത് ഉപയോഗിക്കാൻ നിങ്ങൾ തയ്യാറാണോ?',
 cap_en='PWAs work smoothly on both Android and iPhone devices. Web push notifications are supported on updated iOS versions. Ready to explore this for your store?',
 cap_mg='iPhone-il PWA work cheyyumo? Android-ilum iPhone-ilum orupole prabarthikkum. Ningalude startup-nu ithu upayogikkaamo?')

duo('pwd176', 'institute', 'A', 'classroom', 'ഇന്റർനെറ്റ് ഇല്ലാതെ\nവെബ് പേജ് കാണാമോ?', [('A', 'wide', 'ആദർശേ, സ്റ്റുഡന്റ് പോർട്ടലിൽ നെറ്റ് പോയാൽ വിവരങ്ങൾ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, പിഡബ്ല്യുഎ ആണെങ്കിൽ മുൻപ് തുറന്ന പേജുകൾ ഓഫ്\u200cലൈനായി കാണാം.'), ('A', 'A', 'ഫോണിൽ സേവ് ആയി കിടക്കുമോ?'), ('V', 'wide', 'അതെ, ബ്രൗസർ ക്യാഷ് വഴി പ്രധാന വിവരങ്ങൾ കണക്ഷൻ ഇല്ലാതെയും കാണിക്കാം.'), ('V', 'V', 'കണക്ഷൻ വരുമ്പോൾ പുതിയ വിവരങ്ങൾ താനേ അപ്ഡേറ്റ് ആകും.'), ('A', 'wide', 'കുട്ടികൾക്ക് അത് വളരെ സഹായമാകും.')],
 'നെറ്റ് പോയാലും\nവിവരങ്ങൾ കയ്യിലിരിക്കും', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലെങ്കിലും പിഡബ്ല്യുഎ വഴി പേജുകൾ തുറക്കാൻ സാധിക്കും. ഇൻസ്റ്റിറ്റ്യൂട്ട് പോർട്ടലുകൾക്ക് ഇത് വളരെ ഉപകാരപ്പെടും. കൂടുതൽ കാര്യങ്ങൾ അറിയണോ?',
 cap_en='PWAs allow users to view previously loaded pages even without an internet connection. Perfect for educational portals. Want to learn more about this technology?',
 cap_mg='Internet illaathe web page kaanaamo? Offline aayum vivarangal prabarthikkum. Ningalude institute-nu ithu venamo?')
