# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd124', 'institute', 'B', 'classroom', 'ഡൊമെയ്ൻ സ്വന്തം പേരിൽ തന്നെ വാങ്ങണോ?', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ ഡൊമെയ്ൻ ആരുടെ പേരിൽ വാങ്ങണം?'), ('V', 'V', 'നിമ്മീ, ഡൊമെയ്നും അഡ്മിൻ ആക്സസും എപ്പോഴും സ്ഥാപന ഉടമയുടെ സ്വന്തം ഇമെയിലിൽ ആയിരിക്കണം.'), ('A', 'A', 'അത് മറ്റുള്ളവരെ ഏൽപ്പിച്ചാൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'പിന്നീട് മാറ്റങ്ങൾ വരുത്താനോ മറ്റൊരു ഡെവലപ്പറെ കാണാനോ ബുദ്ധിമുട്ട് നേരിടാം.'), ('V', 'V', 'നിയന്ത്രണം സ്വന്തം കൈയ്യിൽ ഉണ്ടാകുന്നത് ഭാവിയിൽ സുരക്ഷിതത്വം നൽകും.'), ('A', 'wide', 'ഞാൻ എന്റെ സ്വന്തം മെയിൽ ഐഡി തന്നെ നൽകാം.')],
 'ഡൊമെയ്ൻ അക്സസ് സ്വന്തമാക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ ഡൊമെയ്ൻ ഉടമസ്ഥത സ്വന്തം പേരിൽ സൂക്ഷിക്കേണ്ടത് എന്തുകൊണ്ട്? നിങ്ങളുടെ ബിസിനസ് കൺട്രോൾ നിങ്ങളുടെ കൈകളിൽ തന്നെ വേണം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Why domain ownership must always be under your personal or business email. Keep full control of your website. Share your thoughts.',
 cap_mg='Website cheyyumbol domain ownership sontham email-il aakanam. Full control ningalkku venam. Doubts choyikku.')
