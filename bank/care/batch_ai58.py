# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt268', 'old_website', 'A', 'home', '3 കാര്യം: വെബ്സൈറ്റും ഹോസ്റ്റിംഗും\nശ്രദ്ധിക്കുക.', [('A', 'wide', 'അരുണേ, വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഹോസ്റ്റിംഗിനെ കുറിച്ച് എന്തറിയണം?'), ('V', 'V', 'സ്നേഹേ, ഡൊമെയ്ൻ, ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവ പ്രധാനമാണ്.'), ('A', 'A', 'ഇവ മൂന്നും എന്താണ് ചെയ്യുന്നത്?'), ('V', 'wide', 'സൈറ്റിന്റെ വിലാസവും വീടും അപ്\u200cഡേറ്റുകളും ആണവ.'), ('V', 'V', 'ഇവ കൃത്യമായി നോക്കിയില്ലെങ്കിൽ പ്രശ്നമാകും.'), ('A', 'wide', 'ഞാൻ ഈ മൂന്ന് കാര്യങ്ങളും ശ്രദ്ധിച്ചോളാം.')],
 'ഈ മൂന്ന് കാര്യം\nഓർക്കുക.', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റും ഹോസ്റ്റിംഗും തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഡൊമെയ്ൻ മുതൽ മെയിന്റനൻസ് വരെ എങ്ങനെ പ്ലാൻ ചെയ്യണം? ഈ വിവരങ്ങൾ ആർക്കെങ്കിലും ഉപകാരപ്പെടുമോ?',
 cap_en='3 essential things to know about domains and website hosting before you start. How do you plan your maintenance right from day one? Send this to a friend who needs to see it.',
 cap_mg='3 adiyanthara karyangal domains mattum hosting kurichu. Ingane thudangumbol enthokke sradhikkam? Ithupole vivarangalulla ee reel koottukarkku ayachukodukkuka.')
