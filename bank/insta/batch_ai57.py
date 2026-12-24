# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd237', 'clinic', 'A', 'office', 'ഡിഎം അയക്കാൻ\nസമയപരിധി ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിലേക്ക് മെസ്സേജ് അയക്കുന്നവർക്ക് എപ്പോൾ വേണമെങ്കിലും ഓട്ടോമാറ്റിക് റിപ്ലൈ കൊടുക്കാമോ?'), ('V', 'V', 'നേഹേ, ഇല്ല, കസ്റ്റമർ അവസാനം മെസ്സേജ് അയച്ചതിന് ശേഷം 24 മണിക്കൂർ വരെ മാത്രമേ ഓട്ടോമാറ്റിക് ഡിഎം അയക്കാൻ പറ്റൂ.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ പിന്നെ മറുപടി കൊടുക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പിന്നെ നിങ്ങൾക്ക് മാനുവൽ ആയി മറുപടി നൽകാം, പക്ഷെ ഓട്ടോമേഷൻ ആ വിൻഡോയിൽ മാത്രമേ പ്രവർത്തിക്കൂ.'), ('V', 'V', 'അതുകൊണ്ട് പെട്ടെന്ന് തന്നെ മറുപടി നൽകുന്ന രീതിയിൽ സിസ്റ്റം സെറ്റ് ചെയ്യുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ആ സമയപരിധി അറിഞ്ഞത് നന്നായി, കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'മറുപടികൾ കൃത്യസമയത്ത്\nനൽകാൻ ശ്രദ്ധിക്കൂ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷനിൽ 24 മണിക്കൂർ എന്ന സമയപരിധി വളരെ പ്രധാനമാണ്. കസ്റ്റമർക്ക് കൃത്യസമയത്ത് മറുപടി നൽകാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ക്ലിനിക്കിനായി ഇത് സെറ്റ് ചെയ്യണോ?',
 cap_en='The 24-hour window is crucial in Instagram automation. It helps in providing timely replies to customers. Want to set this up for your clinic?',
 cap_mg='Instagram automationil 24 hours window valare pradhanamanu. Customerkku krithyasamayathu reply nalkaan ithu sahayikkum. Clinic-nu ithu venamo?')
