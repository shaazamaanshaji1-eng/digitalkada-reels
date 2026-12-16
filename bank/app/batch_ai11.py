# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd056', 'delivery_business', 'A', 'office', 'കസ്റ്റമേഴ്സ് ആപ്പ് ഫോണിൽ സൂക്ഷിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ഡെലിവറി ബിസിനസിന് പുതിയ ആപ്പ് ഉണ്ടാക്കിയാൽ ആളുകൾ ഇൻസ്റ്റാൾ ചെയ്യുമോ?'), ('V', 'V', 'നേഹേ, എന്നും ഉപയോഗിക്കുന്ന സേവനമാണെങ്കിൽ മാത്രം ആളുകൾ ആപ്പ് ഫോണിൽ വെക്കും.'), ('A', 'A', 'അല്ലെങ്കിൽ എന്താണ് സംഭവിക്കുക?'), ('V', 'wide', 'സ്ഥല പരിമിതി കാരണം ആളുകൾ ഉടൻ അൺഇൻസ്റ്റാൾ ചെയ്തു കളയും.'), ('V', 'V', 'ആദ്യ ഘട്ടത്തിൽ ആപ്പിന് പകരം വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ ആണ് നല്ലത്.'), ('A', 'wide', 'എന്നാൽ തുടക്കത്തിൽ വെബ്സൈറ്റ് വഴി തുടങ്ങാം.')],
 'ആവശ്യമുള്ളപ്പോൾ മാത്രം\nആപ്പ് ചെയ്യുക', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഡെലിവറി ബിസിനസിന് ആപ്പ് വേണോ വെബ്സൈറ്റ് മതിയോ എന്ന് ചിന്തിക്കുകയാണോ? ഉപയോക്താക്കൾ ദിവസവും ഉപയോഗിക്കുന്ന സേവനങ്ങൾക്ക് മാത്രമേ ഫോണിൽ ആപ്പ് സൂക്ഷിക്കാറുള്ളൂ. നിങ്ങളുടെ ബിസിനസ് ആവശ്യത്തിന് ഏതാണ് നല്ലതെന്ന് എങ്ങനെ തീരുമാനിക്കും?',
 cap_en='Are you thinking about building an app for your delivery business? Customers only keep apps they use daily. How do you decide between a website and an app?',
 cap_mg='Delivery business-inu app veno website mathiyo enn chinthikkukയാണോ? Customers daily use cheyyunna appukal mathrame phone-il sookshikkaarullu. Njangalkk മെസ്സേജ് അയക്കൂ.')

duo('apd060', 'startup_founder', 'A', 'shop', 'ഷോപ്പിന് പിഡബ്ല്യുഎ മതിയോ ആപ്പ് വേണോ?', [('A', 'wide', 'സുരേഷേ, തുണിശാലയ്ക്ക് മൊബൈൽ ആപ്പ് ചെയ്യാനുള്ള തയ്യാറെടുപ്പിലാണ്.'), ('V', 'V', 'ബിനൂ, ആപ്പുകൾ നേരിട്ട് സ്റ്റോറുകളിൽ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതുണ്ട്.'), ('A', 'A', 'വെബ്സൈറ്റ് വഴി ചെയ്യാൻ പറ്റുന്ന വഴി ഉണ്ടോ?'), ('V', 'wide', 'പിഡബ്ല്യുഎ ആണെങ്കിൽ ബ്രൗസർ വഴി തന്നെ ആപ്പ് പോലെ ഉപയോഗിക്കാം.'), ('V', 'V', 'കസ്റ്റമേഴ്സിന് പ്ലേ സ്റ്റോറിൽ പോകാതെ എളുപ്പത്തിൽ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ പിഡബ്ല്യുഎ ഓപ്ഷനെക്കുറിച്ച് പഠിക്കാം.')],
 'എളുപ്പമുള്ള വഴികൾ\nആദ്യമേ കണ്ടെത്തൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോറിൽ പോകാതെ തന്നെ ആപ്പ് പോലെ പ്രവർത്തിക്കുന്ന സാങ്കേതികവിദ്യയാണ് പിഡബ്ല്യുഎ. ഷോപ്പുകൾക്കും ഓൺലൈൻ ബിസിനസുകൾക്കും ഇത് വളരെ എളുപ്പമാണ്. കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ.',
 cap_en='PWA lets users install web apps directly without going to the app store. A convenient option for shops and small businesses. Comment APP to learn more.',
 cap_mg='Play Store-il pokaathe app pole upayogikkaavunna PWA-ye kurich ariyaamo? Kooduthal ariyaan APP enn comment cheyyoo.')
