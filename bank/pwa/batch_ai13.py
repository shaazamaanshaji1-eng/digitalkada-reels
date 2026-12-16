# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd047', 'small_shop', 'B', 'shop', 'ബ്രൗസറിൽ നിന്ന് ഫോം സ്ക്രീനിൽ ആക്കാമോ?', [('A', 'wide', 'സുരേഷേ, ബ്രൗസറിൽ നിന്ന് ഫോം സ്ക്രീനിൽ ആക്കാമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, പിഡബ്ല്യുഎ വഴി സാധിക്കും.'), ('A', 'A', 'അതായത് പ്ലേ സ്റ്റോർ വേണ്ടെന്നാണോ?'), ('V', 'wide', 'അതെ, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'ആപ് പോലെ തന്നെ ഫോണിൽ ഇത് വർക്ക് ചെയ്യും.'), ('A', 'wide', 'ഞാൻ ഇത് എന്റെ കടയ്ക്ക് നോക്കട്ടെ.')],
 'പ്ലേ സ്റ്റോർ ഇല്ലാതെ\nആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ബ്രൗസറിൽ നിന്ന് ഫോൺ സ്ക്രീനിൽ ആപ്പ് പോലെ വെബ്സൈറ്റ് കിട്ടാൻ പിഡബ്ല്യുഎ നോക്കൂ. ഇത് ബിസിനസിന് എങ്ങനെയുണ്ട്?',
 cap_en='You can install web apps without Play Store using PWA. How is this helpful for your business?',
 cap_mg='Browser-il ninnu phone screen-il app pole website kittan PWA nokku. Ith business-nu enganeyundu?')

duo('pwd049', 'restaurant', 'B', 'cafe', 'നെറ്റ് ഇല്ലാതെയും മെനു കാണാൻ പറ്റുമോ?', [('A', 'wide', 'റോഷാ, നെറ്റ് ഇല്ലാതെയും മെനു കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, അതെ, പിഡബ്ല്യുഎ വഴി ഭാഗികമായി ഓഫ്\u200cലൈനിൽ കിട്ടും.'), ('A', 'A', 'ഇന്റർനെറ്റ് റേഞ്ച് കുറഞ്ഞ സ്ഥലങ്ങളിൽ വർക്ക് ചെയ്യുമോ?'), ('V', 'wide', 'കണക്ഷൻ ഇല്ലാതിരിക്കുമ്പോഴും പഴയ വിവരങ്ങൾ കാണാം.'), ('V', 'V', 'ആപ്പ് പോലെ ലോഡ് ആകുകയും ചെയ്യും.'), ('A', 'wide', 'കടയിലെ കസ്റ്റമേഴ്സിന് ഇത് വളരെ ഉപകാരപ്പെടും.')],
 'നെറ്റ് ഇല്ലാതെയും\nഭാഗികമായി വർക്ക് ചെയ്യും', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='നെറ്റ് ഇല്ലാതിരിക്കുമ്പോഴും വെബ്സൈറ്റ് ഭാഗികമായി വർക്ക് ചെയ്യുന്ന വിദ്യ. കടയിലെ കസ്റ്റമേഴ്സിന് ഇത് നൽകാം.',
 cap_en='Websites can work partly offline using PWA technology. Try this for your customers.',
 cap_mg='Net illathirikkayumbolum website bhagikamayi work cheyyunna vidya. Kadayile customers-nu ith nalkam.')

duo('pwd052', 'small_shop', 'A', 'gulfoffice', 'പുഷ് നോട്ടിഫിക്കേഷൻ അയക്കാൻ പറ്റുമോ?', [('A', 'wide', 'ആസിഫേ, പുഷ് നോട്ടിഫിക്കേഷൻ അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, അതെ, പിഡബ്ല്യുഎ വഴി അതും സാധ്യമാണ്.'), ('A', 'A', 'ഐഫോണിലും ആൻഡ്രോയിഡിലും കിട്ടുമോ?'), ('V', 'wide', 'ആൻഡ്രോയിഡിൽ പൂർണ്ണമായും, ഐഫോണിൽ പുതിയ വേർഷനിലും കിട്ടും.'), ('V', 'V', 'കസ്റ്റമേഴ്സിന് നേരിട്ട് വിവരങ്ങൾ എത്തിക്കാം.'), ('A', 'wide', 'ഇത് ബിസിനസിന് വളരെ നല്ലതാണല്ലോ.')],
 'നേരിട്ട് നോട്ടിഫിക്കേഷൻ\nഎത്തിക്കാം', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='കസ്റ്റമേഴ്സിന്റെ ഫോണിലേക്ക് നേരിട്ട് നോട്ടിഫിക്കേഷൻ അയക്കാൻ പിഡബ്ല്യുഎ നോക്കൂ.',
 cap_en='Send push notifications directly to customers using PWA. Check this out.',
 cap_mg='Customers-inte phone-ilekku nerittu notification ayakkan PWA nokku.')
