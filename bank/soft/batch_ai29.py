# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd136', 'trader', 'B', 'shop', 'റെഡിമെയ്ഡ് ടൂളുകൾ എപ്പോൾ മാറ്റണം?', [('A', 'wide', 'സുരേഷേ, കടയിലെ ആവശ്യങ്ങൾക്ക് ഇപ്പോൾ റെഡിമെയ്ഡ് ടൂളുകൾ ഉണ്ട്.'), ('V', 'V', 'ബിനൂ, വളർച്ചയ്ക്ക് അനുസരിച്ച് അത് മാറ്റേണ്ടി വരാം.'), ('A', 'A', 'എപ്പോഴാണ് അങ്ങനെ തോന്നുക?'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ് രീതികൾ വളരെ പ്രത്യേകത ഉള്ളതാകുമ്പോൾ.'), ('V', 'V', 'സാധാരണ ടൂളുകളിൽ അത് കിട്ടാതെ വരുമ്പോൾ കസ്റ്റം വേണം.'), ('A', 'wide', 'ശരി, ഞങ്ങളുടെ ആവശ്യങ്ങൾ പരിശോധിക്കാം.')],
 'വളർച്ചയ്ക്കനുസരിച്ച്\nമാറ്റങ്ങൾ വരുത്തുക', topics.CTAS['soft'][0], theme='crm',
 cap_ml='റെഡിമെയ്ഡ് ടൂളുകളിൽ നിന്ന് മാറേണ്ട സാഹചര്യം എന്താണെന്ന് നോക്കാം. കേരളത്തിലെ കടയുടമകൾക്ക്. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When to move away from ready-made tools. For shop owners in Kerala. Share this with your friends.',
 cap_mg='Ready-made toolukalil ninnu marenda saahacharyam enthannu nokkam. Kerala kadayudamakarkayi. Ithu ningalude friendsinu ayachu kodukku.')
