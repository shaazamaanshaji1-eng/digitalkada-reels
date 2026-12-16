# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd082', 'nri_business', 'A', 'teashop', 'ബിസിനസ് ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വേണം', [('A', 'wide', 'വിഷ്ണൂ, ബിസിനസ് ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വേണം.'), ('V', 'V', 'അനൂ, തീർച്ചയായും, അതാണ് ഏറ്റവും സുരക്ഷിതമായ വഴി.'), ('A', 'A', 'മറ്റൊരാൾ എടുത്താൽ എന്താകും?'), ('V', 'wide', 'നിയമപരമായ പ്രശ്നങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ബിസിനസ് തുടങ്ങും മുൻപ് ഡൊമെയ്ൻ സ്വന്തം പേരിൽ രജിസ്റ്റർ ചെയ്യുക.'), ('A', 'wide', 'ഞാൻ ആ കാര്യം ശ്രദ്ധിക്കാം.')],
 'ഡൊമെയ്ൻ സ്വന്തം പേരിൽ\nമാത്രം രജിസ്റ്റർ ചെയ്യുക', topics.CTAS['care'][0], theme='crm',
 cap_ml='ബിസിനസ് ഡൊമെയ്ൻ മറ്റാരുടെയും പേരിൽ രജിസ്റ്റർ ചെയ്യാതിരിക്കുക. സ്വന്തം പേരിൽ തന്നെ വാങ്ങി വെക്കുന്നത് ഭാവിയിൽ ഉപകാരപ്പെടും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Make sure to register your business domain in your own name to avoid future issues. Send this to someone starting a business.',
 cap_mg='Business domain mattaarudeyum peril register cheyyaathirikkuka. Swantham peril thanne vaangi vekkunnathu bhaaviyil upakaarappadum.ee vivaram maruvarkku ariyikkuka.')
