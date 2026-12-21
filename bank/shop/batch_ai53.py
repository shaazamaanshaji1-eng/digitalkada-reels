# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd233', 'spices_export', 'A', 'office', 'ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറി സുരക്ഷിതമാക്കാം', [('A', 'wide', 'രാഹുലേ, സ്പൈസസ് വിൽക്കുന്ന ഓൺലൈൻ സ്റ്റോറിൽ ഡെലിവറി എങ്ങനെ സുഗമമാക്കും?'), ('V', 'V', 'നേഹേ, ഡെലിവറി പങ്കാളികളെ തെരഞ്ഞെടുത്ത് ഷിപ്പിംഗ് പ്ലാൻ നേരത്തെ തയ്യാറാക്കണം.'), ('A', 'A', 'അതിന് എന്തൊക്കെ കാര്യങ്ങൾ വേണം?'), ('V', 'wide', 'പ്രൊഡക്റ്റ് ഫോട്ടോസ്, സ്റ്റോക്ക് വിവരങ്ങൾ, കൃത്യമായ റിട്ടേൺ പോളിസി എന്നിവ വെബ്സൈറ്റിൽ വേണം.'), ('V', 'V', 'ഓർഡർ ലഭിക്കുമ്പോൾ അറിയിപ്പ് കിട്ടാൻ ഓർഡർ നോട്ടിഫിക്കേഷൻ സിസ്റ്റം സഹായിക്കും.'), ('A', 'wide', 'ഇവയെല്ലാം കൃത്യമാക്കി ഡെലിവറി പ്ലാൻ ചെയ്യാം.')],
 'ഷിപ്പിംഗ് പ്ലാൻ തയ്യാറാക്കൂ\nഓർഡറുകൾ നേടൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറിയും ഷിപ്പിംഗും എങ്ങനെ ക്രമീകരിക്കണം? പ്രൊഡക്റ്റ് വിവരങ്ങളും റിട്ടേൺ പോളിസിയും വ്യക്തമായി നൽകണം. നിങ്ങളുടെ അഭിപ്രായം പറയൂ?',
 cap_en='Managing delivery and shipping for your online business in Kerala is crucial. Set proper return policies and automated order notifications. Need more tips?',
 cap_mg='Online shop-ile delivery engane manage cheyyaam? Product vivarangalum return policy-yum vyakthamakaanam. Ningalude abhipraayam parayoo?')

duo('spd234', 'nri_seller', 'A', 'gulfoffice', 'നാട്ടിലെ ബിസിനസിന് ഓൺലൈൻ ഷോപ്പ് വേണോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസിന് ഒരു ഓൺലൈൻ ഷോപ്പ് നടത്തിയാൽ ശരിയാകുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, ഓർഡറുകൾ സ്വീകരിക്കാൻ സിസ്റ്റം സഹായിക്കും.'), ('A', 'A', 'പക്ഷേ ദിവസവും ഇത് എങ്ങനെ കൊണ്ടുപോകും?'), ('V', 'wide', 'ദിവസവും സ്റ്റോക്കും ഓർഡറുകളും ആര് മാനേജ് ചെയ്യും എന്ന് തീരുമാനിക്കണം.'), ('V', 'V', 'കൃത്യമായ ഒരാളെ ഏൽപ്പിക്കുകയോ സിസ്റ്റം സജ്ജമാക്കുകയോ ചെയ്യണം.'), ('A', 'wide', 'ഓർഡർ മാനേജ് ചെയ്യാനുള്ള ആളെ ആദ്യം തീരുമാനിക്കാം.')],
 'ദൂരെ നിന്നും നിയന്ത്രിക്കൂ\nബിസിനസ് വിജയിപ്പിക്കൂ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് നടത്താൻ ഓൺലൈൻ ഷോപ്പ് സഹായിക്കുമോ? ദിവസേനയുള്ള ഓർഡറുകൾ മാനേജ് ചെയ്യാൻ ആളോ സിസ്റ്റമോ വേണം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='Manage your Kerala online business smoothly from the Gulf. Plan who handles daily orders and inventory for hassle-free operations. What is your goal?',
 cap_mg='Gulf-il irunnu naattile business nadathaan online shop sahaayikumo? Daily orders manage cheyyaan aalo system-o venam. Doubts comment cheyyoo?')
