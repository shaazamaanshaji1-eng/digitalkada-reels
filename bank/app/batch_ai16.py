# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd076', 'clinic', 'A', 'office', 'ക്ലിനിക്കിന് ആപ്പ് വേണോ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ ഒരു ക്ലിനിക് ഓണർ. ആപ്പ് വേണോ എന്ന് ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹേ, രോഗികൾ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യില്ലേ? അത് മുൻപ് ചോദിക്കൂ.'), ('A', 'A', 'സത്യം. എനിക്ക് അത് ചോദിച്ചിരുന്നില്ല.'), ('V', 'wide', 'ആപ്പ് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ പുതിയ ഫോണുകളിൽ പ്രശ്നം ഉണ്ടാകും.'), ('V', 'V', 'ടോക്കൺ ബുക്കിംഗിന് വെബ്സൈറ്റ് മതിയാകും.'), ('A', 'wide', 'നാളെ വെബ്സൈറ്റ് തുടങ്ങാം.')],
 'ഇൻസ്റ്റാൾ വേണ്ട കാര്യത്തിൽ\nവെബ്സൈറ്റ് മതി.', topics.CTAS['app'][0], theme='crm',
 cap_ml='ക്ലിനിക് ഓണർമാർക്ക് ആപ്പ് വേണോ എന്നത് ഒരു ചോദ്യമാണ്. ഇൻസ്റ്റാൾ ചെയ്യാൻ എളുപ്പമാണോ എന്ന് പരിശോധിക്കുക. നിങ്ങളുടെ രോഗികൾക്ക് എന്താണ് എളുപ്പമുള്ളത്?',
 cap_en='Clinic owners often ask if they need an app. Check if installation is easy for your patients. What is easiest for your patients?',
 cap_mg='Clinic owners often ask if they need an app. Check if installation is easy for your patients. What is easiest for your patients?')

duo('apd077', 'delivery_business', 'B', 'teashop', 'ആപ്പ് അപ്ഡേറ്റ് വേണം', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ ഡെലിവറി ബിസിനസിൽ ആപ്പ് ഉണ്ട്. അപ്ഡേറ്റ് വേണോ?'), ('V', 'V', 'അനൂ, അതെ, പുതിയ ഫോൺ വേർഷനുകൾക്ക് ആപ്പ് അപ്ഡേറ്റ് ചെയ്യാൻ വേണം.'), ('A', 'A', 'എനിക്ക് അത് മനസ്സിലായില്ല. എന്താണ് റിസ്ക്?'), ('V', 'wide', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ പുതിയ ഫോണുകളിൽ ആപ്പ് പ്രവർത്തിക്കാൻ കുഴപ്പം വരാം.'), ('V', 'V', 'ഇത് നിങ്ങളുടെ ബിസിനസിനെ ബാധിക്കും.'), ('A', 'wide', 'നാളെ അപ്ഡേറ്റ് ചെയ്യിക്കാം.')],
 'പുതിയ ഫോണുകൾക്ക്\nഅപ്ഡേറ്റ് വേണം.', topics.CTAS['app'][0], theme='new',
 cap_ml='ഡെലിവറി ബിസിനസ് ഓണർമാർക്ക് ആപ്പ് അപ്ഡേറ്റ് ചെയ്യേണ്ടത് പരിചയസീനാണ്. പുതിയ ഫോൺ വേർഷനുകൾക്ക് ആപ്പ് പ്രവർത്തിക്കാൻ അപ്ഡേറ്റ് വേണം. നിങ്ങളുടെ ആപ്പ് അപ്ഡേറ്റ് ആണോ?',
 cap_en='Delivery business owners should know that app updates are necessary. New phone versions need updated apps to work properly. Is your app updated?',
 cap_mg='Delivery business owners should know that app updates are necessary. New phone versions need updated apps to work properly. Is your app updated?')

duo('apd079', 'institute', 'B', 'classroom', 'ആപ്പ് മാത്രമല്ല, പിഡബ്ല്യുഎ', [('A', 'wide', 'ആദർശേ, എന്റെ ഇൻസ്റ്റിറ്റൂട്ടിന് ആപ്പ് വേണോ?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ചോദിക്കൂ: വിദ്യാർത്ഥികൾ ഇൻസ്റ്റാൾ ചെയ്യില്ലേ?'), ('A', 'A', 'അതെ, എനിക്ക് അത് ചോദിച്ചിരുന്നില്ല.'), ('V', 'wide', 'ആപ്പിന് പുതിയ ഫോൺ വേർഷനുകൾക്ക് അപ്ഡേറ്റ് വേണം.'), ('V', 'V', 'ഇൻസ്റ്റാൾ വേണ്ട സമയം പിഡബ്ല്യുഎ മതിയാകും.'), ('A', 'wide', 'ശരി, നാളെ പിഡബ്ല്യുഎ തുടങ്ങാം.')],
 'ഇൻസ്റ്റാൾ വേണ്ട സമയം\nപിഡബ്ല്യുഎ മതി.', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റിറ്റൂട്ട് ഓണർമാർക്ക് ആപ്പ് വേണോ എന്നത് ഒരു ചോദ്യമാണ്. ഇൻസ്റ്റാൾ ചെയ്യാൻ എളുപ്പമാണോ എന്ന് പരിശോധിക്കുക. നിങ്ങളുടെ വിദ്യാർത്ഥികൾക്ക് എന്താണ് എളുപ്പമുള്ളത്?',
 cap_en='Institute owners often ask if they need an app. Check if installation is easy for your students. What is easiest for your students?',
 cap_mg='Institute owners often ask if they need an app. Check if installation is easy for your students. What is easiest for your students?')
