# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crt173', 'service_business', 'B', 'cafe', '3 കാര്യം: സെയിൽസ് ടീമിന് സിആർഎം', [('A', 'wide', 'റോഷാ, 3 കാര്യം: സെയിൽസ് ടീമിന് സിആർഎം.'), ('V', 'V', 'ആൽവിനേ, ഒന്ന്, എല്ലാ ലീഡ്സും ഒരൊറ്റ പ്ലാറ്റ്\u200cഫോമിൽ വരണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഫോളോ അപ്പ് തീയതികൾ കൃത്യമായി നോട്ട് ചെയ്യണം.'), ('V', 'V', 'മൂന്ന്, സ്റ്റാഫ് മാറുമ്പോൾ ഡാറ്റ നഷ്ടപ്പെടരുത്.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമായ വിവരമാണ്.')],
 'ലീഡ്സ് നഷ്ടപ്പെടാതെ നോക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['crm'][0], theme='tip',
 cap_ml='സെയിൽസ് ടീമിനായി സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ ടീം ഇത് ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='What are 3 main things to watch when choosing a CRM for a sales team? Does your team use this?',
 cap_mg='Sales team-inayi CRM theredukkumbol sraddhikkenda 3 pradhana karyangal enthokkeyanu? Ningalude team ithu upayogikkunnundo?')
