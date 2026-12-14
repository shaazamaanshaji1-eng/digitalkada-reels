# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd048', 'startup_founder', 'A', 'teashop', 'ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ വലിയ ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, കോഡ് ചെയ്ത ശേഷം ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ പ്രയാസമാണ്.'), ('V', 'V', 'അനൂ, അതുകൊണ്ട് ആദ്യം തന്നെ ഡിസൈൻ പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'ഓരോ പ്രോജക്റ്റിനും അതിന്റേതായ പ്രത്യേകതകൾ ഉണ്ട്.'), ('V', 'wide', 'ആവശ്യമായ ഫീച്ചറുകളും പേജുകളും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'കൃത്യമായ ചോദ്യങ്ങൾ\nചെലവ് നിയന്ത്രിക്കും.', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ഡിസൈൻ മാറ്റങ്ങൾ വരുത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കോഡിംഗിന് മുൻപ് എന്തുകൊണ്ട് പ്രോട്ടോടൈപ്പ് വേണം? നിങ്ങളുടെ ബിസിനസ്സിനായി ഇത് എങ്ങനെ ബാധിക്കും?',
 cap_en='What should you keep in mind when making design changes? Why do you need a prototype before coding? How does this affect your business?',
 cap_mg='Design maatangal varumbol shraddikkേണ്ട karyangal enthokke yaanu? Coding-inu munpu enthukondaanu prototype vendaത്? Ningalude business-inaayi ithu engane baadhikkum?')
