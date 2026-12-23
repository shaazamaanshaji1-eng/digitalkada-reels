# care: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt157', 'new_business', 'B', 'classroom', '3 കാര്യം:\nവെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഓർക്കാൻ', [('A', 'wide', 'ആദർശേ, പുതിയ വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, ആദ്യത്തേത് ഡൊമെയ്ൻ സ്വന്തം ഇമെയിലിൽ വാങ്ങുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഡൊമെയ്നും ഹോസ്റ്റിംഗും റിന്യൂവൽ തീയതികൾ കുറിച്ചുവെക്കുക.'), ('V', 'V', 'മൂന്നാമതായി കൃത്യമായ ബാക്ക്അപ്പ് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ആദ്യം ശ്രദ്ധിക്കാം.')],
 'സുരക്ഷിതമായ വെബ്സൈറ്റ്\nതുടങ്ങാൻ ഇത് ശ്രദ്ധിക്കൂ', topics.CTAS['care'][0], theme='tip',
 cap_ml='പുതിയ വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഓർക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഡൊമെയ്ൻ ഓണർഷിപ്പ്, റിന്യൂവൽ ഡേറ്റ്, ബാക്ക്അപ്പ് എന്നിവ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='3 basic technical steps to check before launching your company website in Kerala: ownership, renewal tracking, and setup backups. Comment to learn more.',
 cap_mg='Puthiya website thudangumbol orkkenda 3 pradhaana karyangal. Domain ownership, renewal date, backup enniva shraddhikkuka. Kooduthal vivarangalkku comment cheyyu.')

