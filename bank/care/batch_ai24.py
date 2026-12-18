# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd108', 'domain_lost', 'A', 'canteen', 'ഡൊമെയ്ൻ നഷ്ടപ്പെട്ടാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അമലേ, ഡൊമെയ്ൻ നഷ്ടപ്പെട്ടാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ആതിരേ, ബിസിനസ് പേര് മറ്റാരെങ്കിലും എടുത്താൽ പിന്നെ തിരിച്ചുകിട്ടാൻ പാടാണ്.'), ('A', 'A', 'അത് വലിയ നഷ്ടമല്ലേ.'), ('V', 'wide', 'അതെ, ബ്രാൻഡ് വാല്യൂ മുഴുവൻ പോകും.'), ('V', 'V', 'അതുകൊണ്ട് കൃത്യസമയത്ത് റിന്യൂ ചെയ്യുക എന്നത് വളരെ പ്രധാനം.'), ('A', 'wide', 'ഞാൻ എന്റെ സുഹൃത്തുക്കളോട് ഈ കാര്യം പറയാം.')],
 'ഡൊമെയ്ൻ നഷ്ടപ്പെടാതെ നോക്കൂ\nകൃത്യമായി റിന്യൂ ചെയ്യുക', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ നഷ്ടപ്പെട്ടാൽ എന്ത് ചെയ്യും? നിങ്ങളുടെ ബിസിനസ് പേര് മറ്റാരെങ്കിലും എടുത്താൽ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ.',
 cap_en='What if you lose your domain? Problems that happen if someone else takes your business name.',
 cap_mg='Domain nashtappettaal enthu cheyyum? Ningalude business peru mattaraengilum eduthaal undakunna preshangal.')
