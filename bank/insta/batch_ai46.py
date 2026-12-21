# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd194', 'clinic', 'B', 'office', '24 മണിക്കൂർ കഴിഞ്ഞാൽ ഡിഎം അയക്കാമോ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിലെ ഇൻസ്റ്റഗ്രാം പേജിൽ രാത്രി സന്ദേശം വന്നാൽ പിന്നീട് ഡിഎം അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, ഉപയോക്താവ് പോസ്റ്റിൽ കമന്റ് ചെയ്യുകയോ ഡിഎം അയക്കുകയോ ചെയ്താൽ മാത്രമേ സിസ്റ്റത്തിന് അയക്കാനാകൂ.'), ('A', 'A', 'അപ്പൊ എപ്പോഴും മെസ്സേജ് അയക്കാം എന്നല്ലേ?'), ('V', 'wide', 'അല്ല. ഉപയോക്താവ് സന്ദേശം അയച്ച് 24 മണിക്കൂറിനുള്ളിൽ മാത്രമേ മറുപടി നൽകാൻ പറ്റൂ.'), ('V', 'V', 'അത് കഴിഞ്ഞാൽ ഒഫീഷ്യൽ എപിഐ വഴി ഓട്ടോമാറ്റിക്കായി ഡിഎം അയക്കാൻ സാധിക്കില്ല.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യസമയത്ത് തന്നെ മറുപടി നൽകാൻ സംവിധാനം വെയ്ക്കാം.')],
 '24 മണിക്കൂർ ലിമിറ്റ്\nശ്രദ്ധിക്കുക.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷനിൽ 24 മണിക്കൂർ പരിധി പ്രധാനമാണ്. ക്ലിനിക്കുകളിലേക്ക് വരുന്ന സന്ദേശങ്ങൾക്ക് കൃത്യസമയത്ത് മറുപടി നൽകാൻ ഔദ്യോഗിക സംവിധാനം സഹായിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയേണ്ടതുണ്ടോ?',
 cap_en='Learn how the 24-hour limit works for official Instagram automation. Instant responses help clinic accounts handle patient messages smoothly. Do you have questions about setup?',
 cap_mg='Instagram automation-ill 24-hour limit charithram aano? Clinic page-ile customer messages automate cheyyunnathu enganeyennu ariyaamo?')
