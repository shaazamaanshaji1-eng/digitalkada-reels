# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt124', 'new_business', 'A', 'office', '3 കാര്യം: വെബ്സൈറ്റും ഡൊമെയ്നും', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: വെബ്സൈറ്റും ഡൊമെയ്നും'), ('V', 'V', 'നേഹേ, ഒന്ന്, ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വാങ്ങുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, കൃത്യമായി ബാക്ക്അപ്പ് സൂക്ഷിക്കുക.'), ('V', 'V', 'മൂന്ന്, ബിസിനസ് ഇമെയിൽ ഐഡി ഉപയോഗിക്കുക.'), ('A', 'wide', 'ഇതുവരെ ഞാൻ ഇത് ശ്രദ്ധിച്ചിരുന്നില്ല.')],
 'ഈ മൂന്ന് കാര്യം\nശ്രദ്ധിച്ചാൽ സുരക്ഷിതം', topics.CTAS['care'][0], theme='tip',
 cap_ml='3 കാര്യം: വെബ്സൈറ്റും ഡൊമെയ്നും. ബിസിനസ് ഓൺലൈനിൽ തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things: Website and domain. Important things to know when starting a business online. Send this to your friends.',
 cap_mg='3 kaaryam: Websiteum domainum. Business onlineil thudangumbol arinjirikkenda pradhana karyangal. Ningalude koottukarkku ithu ayachu kodukku.')

