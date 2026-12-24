# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd170', 'service_business', 'B', 'office', 'ഐഫോണിലും ഈ വെബ് ആപ്പ് വർക്ക് ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ഐഫോണിലും ഈ വെബ് ആപ്പ് വർക്ക് ചെയ്യുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, ഐഫോണിലും ഇത് സപ്പോർട്ട് ചെയ്യും.'), ('A', 'A', 'സഫാരി ബ്രൗസറിൽ നിന്ന് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'അതെ, ഹോം സ്ക്രീനിലേക്ക് ആഡ് ചെയ്യാൻ പറ്റും.'), ('V', 'V', 'പുഷ് നോട്ടിഫിക്കേഷനും ഇപ്പോൾ ഐഫോണിൽ കിട്ടും.'), ('A', 'wide', 'ഇത് എല്ലാ ഡിവൈസിലും ഒരേപോലെ കിട്ടുമോ?')],
 'ഐഫോണിലും ആൻഡ്രോയിഡിലും\nഒരേപോലെ പ്രവർത്തിക്കും', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഐഫോണിലും ആൻഡ്രോയിഡിലും ഒരേപോലെ പ്രവർത്തിക്കുന്ന ഈ സംവിധാനം എന്താണെന്ന് നോക്കൂ. നിങ്ങളുടെ സംരംഭത്തിന് ഇത് അറിയാമോ?',
 cap_en='Check how this works on both iPhone and Android. Does your business know about this?',
 cap_mg='Iphonilum Android-ilum orupole pravarthikkunna ithu engane work cheyyum? Ningalude sambaramthinu ithu ariyamo?')

duo('pwd171', 'restaurant', 'B', 'cafe', 'ആപ്പാണോ അതോ പിഡബ്ല്യുഎ ആണോ നല്ലത്?', [('A', 'wide', 'റോഷാ, ആപ്പാണോ അതോ പിഡബ്ല്യുഎ ആണോ നല്ലത്?'), ('V', 'V', 'ആൽവിനേ, അത് നിങ്ങളുടെ ആവശ്യങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'വലിയ ഫീച്ചറുകൾക്ക് ഏതാണ് വേണ്ടത്?'), ('V', 'wide', 'ഹെവി ഫീച്ചറുകൾക്ക് നേറ്റീവ് ആപ്പ് വേണ്ടി വരും.'), ('V', 'V', 'ലളിതമായ ആവശ്യങ്ങൾക്ക് ഇത് ധാരാളമാണ്.'), ('A', 'wide', 'ഇതിന്റെ ചെലവ് എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?')],
 'ആവശ്യങ്ങൾ അനുസരിച്ച്\nതീരുമാനമെടുക്കുക', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ എന്ന് എങ്ങനെ തീരുമാനിക്കാം? നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം?',
 cap_en='How to decide between a native app and a PWA? Which one suits your business?',
 cap_mg='App veno atho PWA matiyo ennu engane തീരുമാനിക്കാം? Ningalude business-nu aethanu anuyojyam?')
