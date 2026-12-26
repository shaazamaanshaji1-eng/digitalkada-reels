# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd239', 'app_owner', 'A', 'canteen', 'എന്തുകൊണ്ട് ഡിസൈൻ\nമാറ്റങ്ങൾ താമശമാകുന്നു?', [('A', 'wide', 'അമലേ, എന്തുകൊണ്ട് ഡിസൈൻ\nമാറ്റങ്ങൾ താമശമാകുന്നു?'), ('V', 'V', 'ആതിരേ, അത് ഓരോ പ്രോജക്ടിന്റെയും\nസ്വഭാവം അനുസരിച്ചാണ്.'), ('A', 'A', 'ചെലവും സമയവും\nഎങ്ങനെ അറിയാം?'), ('V', 'wide', 'ഫീച്ചറുകളും ആവശ്യങ്ങളും\nപറയുമ്പോൾ വ്യക്തമാകും.'), ('V', 'V', 'ആദ്യം കൃത്യമായ\nചോദ്യങ്ങൾ ചോദിക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ പ്രോജക്ട്\nതുടങ്ങും മുൻപ് ചോദിക്കാം.')],
 'വ്യക്തമായ ചോദ്യാവലി\nതുടക്കത്തിൽ തന്നെ വേണം.', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ഡിസൈൻ മാറ്റങ്ങളും ചെലവുകളും എങ്ങനെ തീരുമാനിക്കപ്പെടുന്നു എന്ന് നോക്കൂ. പുതിയ പ്രോജക്ട് തുടങ്ങുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിയുക. പുതുതായി ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn what decides design changes, costs, and project scope. Know what to ask before starting. Send this to a friend starting a shop.',
 cap_mg='Design maattangalum costum engane തീരുമാനikkappeduvaanennu nokku. Puthiya shop thudangunna friendinu ithu send cheyyu.')

