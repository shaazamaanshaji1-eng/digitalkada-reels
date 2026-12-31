# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd248', 'new_business', 'A', 'office', 'ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ?\nഇത് അറിയുക', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ഇമെയിൽ സാധാരണ ജിമെയിലിൽ നിന്ന് എങ്ങനെ മാറിയിരിക്കുന്നു?'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ പേര് വരുന്ന മെയിൽ ഐഡിയാണ് ബിസിനസ് ഇമെയിൽ.'), ('A', 'A', 'ഇതുപയോഗിച്ചാൽ കസ്റ്റമേഴ്സിന് എന്തെങ്കിലും ഗുണമുണ്ടോ?'), ('V', 'wide', 'ആളുകൾക്ക് സ്ഥാപനത്തിലുള്ള വിശ്വാസ്യത കൂട്ടാൻ ഇത് ഏറെ സഹായിക്കും.'), ('V', 'V', 'ഡൊമെയ്ൻ നെയിം ഒപ്പം ഉള്ളതിനാൽ കാണാൻ വളരെ പ്രൊഫഷണൽ ആയിരിക്കും.'), ('A', 'wide', 'ഞാനും ഉടൻ തന്നെ ഇത് സെറ്റപ്പ് ചെയ്യാം.')],
 'പ്രൊഫഷണൽ ലുക്കിനായി ബിസിനസ്\nഇമെയിൽ ഉപയോഗിക്കൂ', topics.CTAS['care'][0], theme='new',
 cap_ml='സാധാരണ മെയിലിന് പകരം ബിസിനസ് ഇമെയിൽ ഉപയോഗിക്കുന്നത് കൊണ്ട് എന്തൊക്കെ നേട്ടങ്ങളുണ്ട്? ഇത് കസ്റ്റമർ വിശ്വാസം കൂട്ടും. നിങ്ങളുടെ ബിസിനസിന് ഇത്തരം മെയിൽ ഉണ്ടോ?',
 cap_en='Why should you use a business email instead of a personal one? It builds trust with customers. Do you have a business email?',
 cap_mg='Sadharana mailinu pakaram business email upayogikkunnathu enthukondu nannanu? Ithu customer vishwasam kootum. Ningalude businessinu ithu undo?')
