# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd230', 'email_problem', 'A', 'home', 'ഡൊമെയ്ൻ റിന്യൂ മറന്നാൽ ആകാം വലിയ നഷ്ടം', [('A', 'wide', 'അരുണേ, ഡൊമെയ്ൻ പുതുക്കാൻ മറന്നാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'സ്നേഹേ, വെബ്സൈറ്റ് പ്രവർത്തനരഹിതമാകും.'), ('A', 'A', 'അത് തിരിച്ചു കിട്ടാൻ എളുപ്പമാണോ?'), ('V', 'wide', 'ചിലപ്പോൾ ആരെങ്കിലും അത് വാങ്ങിപ്പോകാം.'), ('V', 'V', 'അതുകൊണ്ട് കൃത്യസമയത്ത് റിന്യൂ ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ തീയതി നോക്കി വെക്കാം.')],
 'ഡൊമെയ്ൻ കാലാവധി ശ്രദ്ധിക്കുക\nകൃത്യമായി പുതുക്കുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ എന്തൊക്കെ പ്രശ്നങ്ങൾ ഉണ്ടാകാം? വെബ്സൈറ്റ് നഷ്ടപ്പെടാൻ വരെ ഇത് കാരണമാകും. നിങ്ങളുടെ ഡൊമെയ്ൻ കാലാവധി എപ്പോഴാണ് തീരുന്നത്?',
 cap_en='What happens if you forget to renew your domain name? You might even lose your website address completely. When does your domain expire?',
 cap_mg='Domain renew cheyyaan marannaal enthokke praswangal undaakaam? Website nashtappedaan vare ithu kaaranamaakum. Ningalude domain kaalavadhi eppozaanu theerunathu?')
