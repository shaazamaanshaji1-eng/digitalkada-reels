# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd137', 'email_problem', 'B', 'shop', 'ബിസിനസ് ഇമെയിൽ ഐഡി എന്തുകൊണ്ട് വേണം?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് ഇമെയിൽ ഐഡി എന്തുകൊണ്ട് വേണം?'), ('V', 'V', 'ബിനൂ, സാധാരണ മെയിലിനേക്കാൾ വിശ്വാസ്യത കൂടും.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രയോജനം?'), ('V', 'wide', 'കസ്റ്റമേഴ്സിന് നിങ്ങളെ വേഗത്തിൽ തിരിച്ചറിയാം.'), ('V', 'V', 'ബ്രാൻഡിന്റെ മൂല്യം ഇത് വഴി ഉയരും.'), ('A', 'wide', 'ഇന്ന് തന്നെ ഇത് മാറ്റണം.')],
 'ബിസിനസ് വിശ്വാസ്യത കൂട്ടുക.\nസ്വന്തം ഇമെയിൽ ഉപയോഗിക്കുക.', topics.CTAS['care'][0], theme='faq',
 cap_ml='ബിസിനസ് ഇമെയിൽ ഐഡി എന്തുകൊണ്ട് വേണം? സാധാരണ മെയിലിനേക്കാൾ വിശ്വാസ്യത കിട്ടും. നിങ്ങളുടെ ബിസിനസിന് സ്വന്തം മെയിൽ ഉണ്ടോ?',
 cap_en='Why do you need a business email ID? It builds more trust than a normal mail. Does your business have one?',
 cap_mg='Business email ID enthukondu venam? Sadharana mailinekkal viswasatha kittum. Ningalude business-nu own mail undo?')
