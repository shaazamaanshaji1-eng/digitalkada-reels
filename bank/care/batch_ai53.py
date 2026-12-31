# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd242', 'new_business', 'A', 'shop', 'ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ?\nഇത് അറിഞ്ഞിരിക്കുക', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ? ഇത് അറിഞ്ഞിരിക്കുക'), ('V', 'V', 'ബിനൂ, സ്വന്തം ഡൊമെയ്ൻ പേരിൽ ഉള്ള മെയിൽ ഐഡിയാണിത്.'), ('A', 'A', 'സാധാരണ മെയിൽ പോരാേ?'), ('V', 'wide', 'ഇത് ഉപഭോക്താക്കളിൽ വിശ്വാസ്യത കൂട്ടും.'), ('V', 'V', 'ബിസിനസ് വളരുമ്പോൾ ഇത് വളരെ അത്യാവശ്യമാണ്.'), ('A', 'wide', 'ഞാനും ഉടൻ ഒരു ബിസിനസ് ഇമെയിൽ തുടങ്ങാം.')],
 'പ്രൊഫഷണൽ ലുക്കിന്\nബിസിനസ് ഇമെയിൽ വേണം', topics.CTAS['care'][0], theme='new',
 cap_ml='സാധാരണ മെയിലിന് പകരം സ്വന്തം ഡൊമെയ്നിൽ മെയിൽ ഉണ്ടാക്കുന്നത് എന്ത് കൊണ്ടാണ് നല്ലത്? ഇത് നിങ്ങളുടെ ബിസിനസിന് പ്രൊഫഷണൽ ലുക്ക് തരും.',
 cap_en='Why use a business email instead of a personal one? Build trust with your own domain email.',
 cap_mg='Business email enthinu? Ithu oru professional look tharum. Ningalithu use cheyyunundo?')

duo('dmd243', 'domain_lost', 'A', 'cafe', 'ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ?\nവലിയ നഷ്ടം വരാം', [('A', 'wide', 'റോഷാ, ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ? വലിയ നഷ്ടം വരാം'), ('V', 'V', 'ആൽവിനേ, ഡൊമെയ്ൻ കാലാവധി തീർന്നാൽ സൈറ്റ് കിട്ടാതെ പോകും.'), ('A', 'A', 'മറ്റാരെങ്കിലും ഇത് വാങ്ങിങ്ങ്കിലോ?'), ('V', 'wide', 'തീർച്ചയായും, ആ ഡൊമെയ്ൻ നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'കൃത്യമായ തീയതി നോക്കി റിന്യൂ ചെയ്യുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഡെവലപ്പറെ വിളിച്ചു നോക്കാം.')],
 'ഡൊമെയ്ൻ ഡേറ്റ്\nമറക്കാതെ നോക്കുക', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ ബിസിനസിന് വലിയ പണിയാകും. ഡൊമെയ്ൻ നഷ്ടപ്പെടാൻ ഇത് കാരണമാകും. നിങ്ങളുടെ ഡൊമെയ്ൻ കാലാവധി എപ്പോഴാണ്?',
 cap_en='What happens if you forget to renew your domain? You might lose it completely. Check your renewal date.',
 cap_mg='Domain renew cheyyaan marannaal enthu sambhavikkum? Check your domain expiry date today.')

duo('dmd245', 'new_business', 'A', 'teashop', 'ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ\nസ്വന്തം പേരിൽ വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വേണോ?'), ('V', 'V', 'അനൂ, ആദ്യം തന്നെ ഡൊമെയ്ൻ സ്വന്തം പേരിൽ രജിസ്റ്റർ ചെയ്യുക.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ഇത് ഇത്ര പ്രധാനം?'), ('V', 'wide', 'ബ്രാൻഡ് നെയിം സേഫ് ആയിരിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'മറ്റാരും അത് പിന്നീട് തട്ടിയെടുക്കില്ല.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഡൊമെയ്ൻ ബുക്ക് ചെയ്യാം.')],
 'സ്വന്തം ഡൊമെയ്ൻ\nബ്രാൻഡിന് കരുത്താണ്', topics.CTAS['care'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വാങ്ങേണ്ടത് എന്ത്കൊണ്ട്? ബ്രാൻഡ് സുരക്ഷയ്ക്ക് ഇത് വളരെ അത്യാവശ്യമാണ്.',
 cap_en='Should you register your domain in your own name when starting a business? Yes, protect your brand.',
 cap_mg='Business thudangumbol domain sontham peril vaangendathu enthukondu? Ithu ariyuka.')

duo('dmd246', 'old_website', 'B', 'canteen', 'വെബ്സൈറ്റ് മെയിന്റനൻസ്\nഎന്തിനാണ് ഇത്ര പ്രധാനം?', [('A', 'wide', 'അമലേ, വെബ്സൈറ്റ് മെയിന്റനൻസ് എന്തിനാണ് ഇത്ര പ്രധാനം?'), ('V', 'V', 'ആതിരേ, സൈറ്റ് സുരക്ഷിതമായി സൂക്ഷിക്കാൻ ഇത് വേണം.'), ('A', 'A', 'ഇത് പതിവായി ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അപ്ഡേറ്റുകളും ചെറിയ ഫിക്സുകളും ചെയ്തു കൊണ്ടിരിക്കണം.'), ('V', 'V', 'അപ്പോൾ മാത്രമേ സൈറ്റ് തടസ്സമില്ലാതെ നടക്കൂ.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ മെയിന്റനൻസ് സ്റ്റാർട്ട് ചെയ്യാം.')],
 'മെയിന്റനൻസ് ഉണ്ടെങ്കിൽ\nസൈറ്റ് സേഫ് ആണ്', topics.CTAS['care'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ഉണ്ടാക്കിയാൽ മാത്രം പോരാ, മെയിന്റനൻസ് വളരെ അത്യാവശ്യമാണ്. സൈറ്റ് സുരക്ഷിതമായി വെക്കാൻ ഇത് എങ്ങനെ സഹായിക്കുന്നു?',
 cap_en='Why website maintenance matters: keep your site secure and updated at all times.',
 cap_mg='Website maintenance enthinaanu? Ithillengil enthu sambhavikkum?')

