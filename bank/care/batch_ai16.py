# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd073', 'email_problem', 'B', 'shop', 'ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ?'), ('V', 'V', 'ബിനൂ, ഉപയോക്താക്കൾക്ക് വിശ്വാസ്യത കൂടും.'), ('A', 'A', 'സാധാരണ ജിമെയിൽ പോരെ?'), ('V', 'wide', 'പേഴ്സണൽ മെയിൽ പ്രൊഫഷണൽ ആയി തോന്നില്ല.'), ('V', 'V', 'ഡൊമെയ്ൻ പേരിൽ ഉള്ള മെയിൽ വേണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അത് മാറ്റാം.')],
 'ബിസിനസ് മെയിൽ\nവിശ്വാസ്യത നൽകും', topics.CTAS['care'][0], theme='faq',
 cap_ml='സാധാരണ മെയിലിന് പകരം ബിസിനസ് ഇമെയിൽ ഉപയോഗിക്കൂ. വിശ്വാസ്യത വർദ്ധിപ്പിക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Use a business email instead of personal ones to build trust. Share this with others.',
 cap_mg='Business email upayogikkuka. Vishwasayatha kootan ithu sahayamakum. Send this to a friend.')
