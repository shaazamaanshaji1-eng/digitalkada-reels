# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt215', 'home_baker', 'B', 'canteen', '3 കാര്യം: വെബ്സൈറ്റ് തുക നിശ്ചയിക്കാൻ', [('A', 'wide', 'അമലേ, ഒരു ഓൺലൈൻ ഷോപ്പ് ചെയ്യാൻ എന്തൊക്കെ കാര്യങ്ങളാണ് തുക നിശ്ചയിക്കുന്നത്?'), ('V', 'V', 'ആതിരേ, നിങ്ങൾക്ക് ആവശ്യമായ പേജുകളുടെ എണ്ണവും പ്രത്യേക ഫീച്ചറുകളുമാണ് പ്രധാനം.'), ('A', 'A', 'ഹോസ്റ്റിംഗ് തുകയും ഇതിൽ ഉൾപ്പെടുമോ?'), ('V', 'wide', 'അതെ, ഹോസ്റ്റിംഗ് തുകയും പ്രതിവർഷ പരിപാലന ചിലവുകളും ഇതിനെ സ്വാധീനിക്കും.'), ('V', 'V', 'കൃത്യമായ ആവശ്യങ്ങൾ മനസ്സിലാക്കി അതിനനുസരിച്ച് ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('A', 'wide', 'മനസ്സിലായി, എങ്കിൽ ഞാൻ ആവശ്യമായ വിവരങ്ങൾ പട്ടികപ്പെടുത്താം.')],
 'ആവശ്യങ്ങൾ കൃത്യമായി അറിഞ്ഞ്\nവെബ്സൈറ്റ് പണിയാൻ ആരംഭിക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='3 കാര്യം: ഓൺലൈൻ വെബ്സൈറ്റ് ചെലവുകൾ തീരുമാനിക്കുന്ന ഘടകങ്ങൾ അറിയാമോ? ഫീച്ചറുകൾ, പേജുകൾ, മെയിന്റനൻസ് എന്നിവ ഇതിൽ പ്രധാനമാണ്. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 factors that actually determine the final cost of a business website. Pages, hosting, and custom features vary by project requirements. Share your thoughts in comments.',
 cap_mg='3 karyam: Online website cost therumaanikkunna ghatakangal ariyaamo? Features, pages, maintenance pradhanamaanu. Doubt thazhe comment cheyyu.')

