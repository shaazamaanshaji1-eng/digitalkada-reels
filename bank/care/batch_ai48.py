# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt221', 'new_business', 'B', 'classroom', '3 കാര്യം: ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വേണം', [('A', 'wide', 'ആദർശേ, ഡൊമെയ്ൻ വാങ്ങുമ്പോൾ എന്തൊക്കെയാണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ഇത് നിങ്ങളുടെ സ്വന്തം പേരിൽ തന്നെ രജിസ്റ്റർ ചെയ്യുക.'), ('A', 'A', 'ഡെവലപ്പർ വാങ്ങി തന്നാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'wide', 'അവർ വാങ്ങിയാൽ പിന്നീട് മാറ്റാൻ ബുദ്ധിമുട്ട് ഉണ്ടായേക്കാം.'), ('V', 'V', 'അഡ്മിൻ ആക്സസ് നിങ്ങളുടെ കയ്യിൽ തന്നെ ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം ഡെവലപ്പറോടു സംസാരിച്ചു ഉറപ്പുവരുത്താം.')],
 'ഡൊമെയ്ൻ കൺട്രോൾ\nഎപ്പോഴും നിങ്ങളുടെ കയ്യിൽ.', topics.CTAS['care'][0], theme='tip',
 cap_ml='ഡൊമെയ്ൻ വാങ്ങുമ്പോൾ സ്വന്തം പേരിൽ രജിസ്റ്റർ ചെയ്യാൻ ശ്രദ്ധിക്കുക. അഡ്മിൻ ആക്സസ് നിങ്ങളുടെ കയ്യിലാണോ?',
 cap_en='Make sure to register your domain in your own name. Do you have admin access?',
 cap_mg='Domain vangumbol swantham peril register cheyyuka. Admin access ningalude kayil undo?')
