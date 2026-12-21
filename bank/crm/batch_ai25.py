# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd114', 'service_business', 'B', 'home', 'സിആർഎം എടുക്കുമ്പോൾ റേറ്റ്\nതീരുമാനിക്കുന്നത് എന്താണ്?', [('A', 'wide', 'അരുണേ, സിആർഎം ചെയ്യണം എന്നുണ്ട്, പക്ഷേ ഇതിന്റെ ചെലവ് എങ്ങനെയാണ് മാറുന്നത്?'), ('V', 'V', 'സ്നേഹേ, നിങ്ങൾക്ക് ആവശ്യമുള്ള ഫീച്ചറുകളും എത്ര സ്റ്റാഫ് ഇത് ഉപയോഗിക്കുന്നു എന്നതും നോക്കിയാണ് ഇത് മാറുന്നത്.'), ('A', 'A', 'റെഡിമേഡ് എടുത്താൽ പോരേ?'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ് രീതിക്ക് അനുസരിച്ച് മാറ്റങ്ങൾ വരുത്തണമെങ്കിൽ കസ്റ്റം സിആർഎം വേണ്ടിവരും.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയും ഇതിന്റെ ഘടകങ്ങളാണ്.'), ('A', 'wide', 'അപ്പോൾ നമ്മുടെ ആവശ്യങ്ങൾ കൃത്യമായി അറിഞ്ഞു വേണം തുടങ്ങാൻ.')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച്\nസിസ്റ്റം തിരഞ്ഞെടുക്കാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് അനുയോജ്യമായ സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഫീച്ചറുകളും ഉപയോഗിക്കുന്നവരുടെ എണ്ണവുമാണ് പ്രധാനം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Understand what factors determine the cost of a CRM for your business. Choose features based on your needs. Message us for a consultation.',
 cap_mg='Ningalude business-inu anuyojyamaya CRM thiranjedukkumbol shradhikkenda karyangal. Features-um users-um annu pradhanam. Message cheyyu.')
