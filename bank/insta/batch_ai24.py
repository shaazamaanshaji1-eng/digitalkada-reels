# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd098', 'restaurant', 'A', 'cafe', 'രാത്രി വരുന്ന ഇൻസ്റ്റഗ്രാം മെസ്സേജിന് \nആര് മറുപടി നൽകും?', [('A', 'wide', 'റോഷാ, ഹോട്ടൽ അടച്ച ശേഷം രാത്രി വരുന്ന ഡിഎമ്മുകൾക്ക് മറുപടി കിട്ടാത്തത് വലിയ പ്രശ്നമാണ്.'), ('V', 'V', 'ആൽവിനേ, അതിനാണ് ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നത്, ഇതിലൂടെ 24 മണിക്കൂറും മറുപടി നൽകാം.'), ('A', 'A', 'കസ്റ്റമർ ചോദിക്കുന്ന കാര്യങ്ങൾക്ക് കൃത്യമായ മറുപടി കിട്ടുമോ?'), ('V', 'wide', 'മെറ്റയുടെ നിയമം അനുസരിച്ച് 24 മണിക്കൂറിനുള്ളിൽ വരുന്ന മെസ്സേജുകൾക്ക് ഓട്ടോമാറ്റിക് റിപ്ലൈ നൽകാം.'), ('V', 'V', 'മെനു കാർഡോ ലൊക്കേഷനോ ഒക്കെ സെറ്റ് ചെയ്താൽ കസ്റ്റമർക്ക് ഉടൻ മറുപടി കിട്ടും.'), ('A', 'wide', 'എന്നാൽ രാത്രിയും കസ്റ്റമർ പോവില്ലല്ലോ, ഇത് നല്ലതാണ്.')],
 'രാത്രിയും കസ്റ്റമർക്ക്\nഉടൻ മറുപടി', topics.CTAS['insta'][0], theme='crm',
 cap_ml='രാത്രി വരുന്ന കസ്റ്റമർ മെസ്സേജുകൾ ഇനി മിസ്സ് ആവില്ല. ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ വഴി 24 മണിക്കൂറും നിങ്ങളുടെ ബിസിനസ് ആക്ടീവ് ആയിരിക്കും. കൂടുതൽ അറിയണോ?',
 cap_en='Never miss a customer message at night. Keep your business active 24/7 with Instagram automation. Want to know more?',
 cap_mg='Raathri varunna customer messages ini miss aavilla. Instagram automation vazhi 24 hoursum business active aakkam. Kooduthal ariyanamo?')

duo('igd099', 'service_business', 'B', 'office', 'കമന്റ് ചെയ്തവർക്ക് ഡിഎം അയക്കുന്ന \n24 മണിക്കൂർ ലിമിറ്റ് അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ പോസ്റ്റിൽ കമന്റ് ചെയ്യുന്നവർക്ക് എപ്പോൾ വേണമെങ്കിലും ഡിഎം അയക്കാമോ?'), ('V', 'V', 'നേഹേ, ഇല്ല, ഇൻസ്റ്റഗ്രാം നിയമപ്രകാരം അവർ അവസാനമായി മെസ്സേജ് അയച്ച് 24 മണിക്കൂറിനുള്ളിൽ മാത്രമേ പറ്റൂ.'), ('A', 'A', 'അതുകഴിഞ്ഞാൽ പിന്നെ ഓട്ടോമാറ്റിക് ആയി മെസ്സേജ് പോകില്ലേ?'), ('V', 'wide', 'ഇല്ല, ആ വിൻഡോ കഴിഞ്ഞാൽ നമുക്ക് ഓട്ടോമേഷൻ വഴി മെസ്സേജ് അയക്കാൻ പറ്റില്ല.'), ('V', 'V', 'അതുകൊണ്ടാണ് കസ്റ്റമർ കമന്റ് ചെയ്ത ഉടൻ തന്നെ മറുപടി നൽകാൻ ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നത്.'), ('A', 'wide', 'ഈ സമയം ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടുമല്ലോ.')],
 'സമയപരിധി കൃത്യമായി\nമനസ്സിലാക്കി തുടങ്ങൂ', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം ഓട്ടോമേഷനിലെ 24 മണിക്കൂർ നിയമം അറിയാമോ? കസ്റ്റമർക്ക് കൃത്യസമയത്ത് മറുപടി നൽകാൻ ഇത് അറിഞ്ഞിരിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Do you know the 24-hour rule in Instagram DM automation? Essential knowledge for responding to customers on time. Ask your doubts.',
 cap_mg='Instagram DM automation-ile 24 hour rule ariyamon? Customer-ku krithya samayathu marupadi nalkan ithu ariyanam. Ningalude doubts chodhikkoo.')
