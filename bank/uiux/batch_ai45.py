# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd225', 'nri_business', 'A', 'gulfoffice', 'ഡിസൈൻ മാറ്റങ്ങൾ എളുപ്പത്തിൽ വരുത്താമോ?', [('A', 'wide', 'ആസിഫേ, നമ്മുടെ വെബ്സൈറ്റിൽ പുതിയ ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ താമസം എടുക്കുമോ?'), ('V', 'V', 'ഷഹാനേ, കോഡിംഗ് തുടങ്ങുന്നതിന് മുൻപ് പ്രോട്ടോടൈപ്പ് വഴി ഡിസൈൻ തീരുമാനിച്ചാൽ വേഗത്തിൽ ചെയ്യാം.'), ('A', 'A', 'നേരത്തെ മാറ്റങ്ങൾ കണ്ടുനോക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ഫിഗ്മ പോലുള്ള ടൂളുകളിൽ ക്ലിക്ക് ചെയ്തു ഡിസൈൻ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് കാണാം.'), ('V', 'V', 'ഫങ്ഷനുകളുടെ എണ്ണവും പേജ് ഘടനയുമാണ് മാറ്റങ്ങൾക്ക് എടുക്കുന്ന സമയം നിശ്ചയിക്കുന്നത്.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, ആദ്യം ഡിസൈൻ ഫൈനൽ ചെയ്യാം.')],
 'തുടങ്ങും മുൻപേ ഡിസൈൻ\nകണ്ടു വിലയിരുത്തൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='ഗൾഫിലും നാട്ടിലുമുള്ള ബിസിനസ്സ് ഉടമകൾ സ്വന്തം വെബ്സൈറ്റും ആപ്പും ഡിസൈൻ ചെയ്യുമ്പോൾ പ്രോട്ടോടൈപ്പുകൾ മുൻകൂട്ടി കണ്ട് ബോധ്യപ്പെടുക. കോഡ് മാറ്റുന്നതിലും എളുപ്പമാണ് ഡിസൈനിൽ തിരുത്തലുകൾ വരുത്തുന്നത്. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Business owners should review clickable designs before software coding begins. Making design adjustments early prevents rework later. Need help structuring your website layout?',
 cap_mg='Gulf-ilum naattilum ulla business udamakal swantham website-um app-um design cheyyumbol prototype munkootti kandu bodhyappedu. Design-ile thiruthalukal munpe varuthaam.')
