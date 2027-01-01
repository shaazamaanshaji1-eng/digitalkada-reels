# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd250', 'domain_lost', 'A', 'shop', 'ഡൊമെയ്ൻ ഡെവലപ്പർ പേരിലാണോ?\nഇതു ഉടൻ ചെക്ക് ചെയ്യൂ', [('A', 'wide', 'സുരേഷേ, ഡൊമെയ്ൻ ഡെവലപ്പറുടെ പേരിലായാൽ എന്താണ് പ്രശ്നം?'), ('V', 'V', 'ബിനൂ, പിന്നീട് മാറ്റങ്ങൾ വരുത്താൻ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'ഇത് എങ്ങനെ സ്വന്തം പേരിലേക്ക് മാറ്റാം?'), ('V', 'wide', 'അക്കൗണ്ട് നിങ്ങളുടെ ഈമെയിൽ ഐഡിയിൽ ആക്കണം.'), ('V', 'V', 'നിയമപരമായ ഉടമസ്ഥത നിങ്ങളിൽ തന്നെ വേണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇത് പരിശോധിക്കാം.')],
 'ഡൊമെയ്ൻ നിങ്ങളുടെ സ്വന്തം\nപേരിൽ തന്നെ രജിസ്റ്റർ ചെയ്യുക.', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ നെയിം വേറെ ആരുടെയെങ്കിലും പേരിലാണോ? ഉടൻ പരിശോധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en="Is your domain in your developer's name? Check this to avoid future issues.",
 cap_mg='Domain developer-inte perilaano? Ithu check cheyyuka.')
