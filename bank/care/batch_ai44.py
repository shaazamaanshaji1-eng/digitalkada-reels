# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd199', 'email_problem', 'A', 'home', 'ഡൊമെയ്ൻ കാലാവധി കഴിഞ്ഞാൽ?', [('A', 'wide', 'അരുണേ, ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'സ്നേഹേ, സൈറ്റ് പെട്ടെന്ന് പ്രവർത്തനരഹിതമാകും.'), ('A', 'A', 'ഡാറ്റ നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'കാലാവധി കഴിഞ്ഞാൽ വിലാസം മറ്റുള്ളവർക്ക് കിട്ടാം.'), ('V', 'V', 'കൃത്യസമയത്ത് റിന്യൂ ചെയ്യാൻ ശ്രദ്ധിക്കുക.'), ('A', 'A', 'ഇതിനുള്ള റിമൈൻഡർ എങ്ങനെ വെക്കാം?'), ('V', 'wide', 'ആപ്പ് വഴി ഡേറ്റ് നോട്ട് ചെയ്തു വെക്കാം.'), ('A', 'wide', 'ഞാൻ ഇപ്പൊ നോട്ട് ചെയ്യാം.')],
 'ഡൊമെയ്ൻ കാലാവധി ശ്രദ്ധിക്കുക\nസൈറ്റ് മുടങ്ങാതെ നടത്താം', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ സൈറ്റ് ഡൗൺ ആകാൻ സാധ്യതയുണ്ട്. കൃത്യസമയത്ത് റിന്യൂ ചെയ്യുന്നത് വഴി വലിയ നഷ്ടങ്ങൾ ഒഴിവാക്കാം. അവസാന തീയതി ഓർമ്മ വെക്കാറുണ്ടോ?',
 cap_en='If you forget to renew the domain, your site can go down. Renewing on time avoids major losses. Do you remember your expiry date?',
 cap_mg='Domain renew cheyyan marannal site down aakan sadhyatayundu. Kriyasamyathil renew cheyyunathu vazhi valiya nashtangal ozhivaakam. Avasaanathe theeyathi ormma vekkarundo?')
