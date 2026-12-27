# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('blt165', 'service_business', 'B', 'office', '3 കാര്യം: ഡിജിറ്റൽ ബില്ലിംഗ് ശീലങ്ങൾ', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: ഡിജിറ്റൽ ബില്ലിംഗ് ശീലങ്ങൾ'), ('V', 'V', 'നേഹേ, ആദ്യം കെവൈസി പൂർത്തിയാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഓട്ടോമാറ്റിക് റസീപ്റ്റ് സെറ്റ് ചെയ്യുക.'), ('V', 'V', 'മൂന്നാമത് ജിഎസ്ടി വിവരങ്ങൾ ചേർക്കുക.'), ('A', 'wide', 'ഇനി ഇത് ചെയ്യാം.')],
 'ബില്ലിംഗ് ലളിതമാക്കാൻ\nഈ 3 കാര്യം', topics.CTAS['bill'][0], theme='tip',
 cap_ml='ഡിജിറ്റൽ ബില്ലിംഗിനായി അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ.',
 cap_en='3 important digital billing tips for businesses.',
 cap_mg='Digital billing-inu ariyendiya 3 karyangal.')

