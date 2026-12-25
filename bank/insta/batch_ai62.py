# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd256', 'restaurant', 'B', 'cafe', 'ഫോളോ അല്ലെങ്കിൽ ലൈക്ക് ബോട്ടുകൾ\nഉപയോഗിച്ചാൽ പേജ് പോകുമോ?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റ് പേജിൽ ലൈക്ക് കൂട്ടാൻ ബോട്ട് ഉപയോഗിച്ചാൽ എന്താണ് കുഴപ്പം?'), ('V', 'V', 'ആൽവിനേ, അത്തരം ബോട്ടുകൾ ഇൻസ്റ്റഗ്രാം റൂൾസിന് എതിരാണ്.'), ('A', 'A', 'പേജ് ബ്ലോക്ക് ആകാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'അതെ, അക്കൗണ്ട് സ്ഥിരമായി നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഓട്ടോമേഷന് ഒഫീഷ്യൽ എപിഐ മാത്രം ഉപയോഗിക്കുക.'), ('A', 'wide', 'ഫേക്ക് ബോട്ടുകൾ ഇനി ഉപയോഗിക്കില്ല.')],
 'ഫേക്ക് ബോട്ടുകൾ ഒഴിവാക്കി\nപേജ് സുരക്ഷിതമാക്കൂ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഫോളോ ലൈക്ക് ബോട്ടുകൾ ഉപയോഗിക്കുന്നത് ഇൻസ്റ്റഗ്രാം അക്കൗണ്ട് പൂട്ടിപ്പോകാൻ കാരണമാകും. ഔദ്യോഗിക ഓട്ടോമേഷൻ വഴികൾ മാത്രം സ്വീകരിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Using fake follow or like bots can ban your Instagram account permanently. Always use official methods. Have questions about page safety?',
 cap_mg='Follow like bots upayogichaal account pokumo? Ithu varelaam account ban aakaam. Clear doubt undo?')

duo('igd257', 'service_business', 'A', 'teashop', 'ഓട്ടോമാറ്റിക് ഡിഎം ചെയ്യാൻ\nഎന്താണ് ആദ്യം വേണ്ടത്?', [('A', 'wide', 'വിഷ്ണൂ, സേവനങ്ങൾ അന്വേഷിച്ച് വരുന്നവർക്ക് ഓട്ടോമാറ്റിക് ഡിഎം അയക്കണം.'), ('V', 'V', 'അനൂ, ആദ്യം ഒരു പ്രൊഫഷണൽ ബിസിനസ് അക്കൗണ്ട് വേണം.'), ('A', 'A', 'മെസ്സേജ് അയക്കുന്നതിൽ എന്തെങ്കിലും നിബന്ധനകൾ ഉണ്ടോ?'), ('V', 'wide', 'കസ്റ്റമർ ആദ്യം മെസ്സേജ് അയക്കുകയോ കമന്റ് ചെയ്യുകയോ വേണം.'), ('V', 'V', 'അവർ മെസ്സേജ് അയച്ച് 24 മണിക്കൂറിനുള്ളിൽ മാത്രം മറുപടി പോകും.'), ('A', 'wide', 'ബിസിനസ് അക്കൗണ്ട് ആദ്യം റെഡിയാക്കാം.')],
 'ബിസിനസ് പേജ് തുടങ്ങി\nഓട്ടോമേഷൻ ചെയ്യൂ', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഓട്ടോമാറ്റിക് ഡിഎം സിസ്റ്റം തുടങ്ങാൻ പ്രൊഫഷണൽ ബിസിനസ് അക്കൗണ്ട് ആവശ്യമാണ്. 24 മണിക്കൂർ ലിമിറ്റ് മനസ്സിലാക്കി മുന്നോട്ട് പോകാം. പുതിയതായി തുടങ്ങുന്ന സുഹൃത്തിന് ഷെയർ ചെയ്യൂ.',
 cap_en='Requirements for automated Instagram DMs include a professional account and 24-hour window setup. Send this to a friend starting a new shop!',
 cap_mg='Automated DM set cheyyaan enthaanu vendathu? Business account venam. Kadam thudangunna suhruthine ithu ayakkam!')

