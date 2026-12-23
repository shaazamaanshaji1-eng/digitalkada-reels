# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd225', 'shop_owner', 'A', 'teashop', 'ഡിഎം അയക്കാൻ 24 മണിക്കൂർ ലിമിറ്റോ?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർക്ക് എപ്പോൾ വേണമെങ്കിലും തിരിച്ച് ഡിഎം അയക്കാമോ?'), ('V', 'V', 'അനൂ, അവസാന മെസ്സേജ് വന്ന് 24 മണിക്കൂറിനുള്ളിൽ മാത്രം മറുപടി അയക്കാം.'), ('A', 'A', 'അതിന് ശേഷം അയക്കാൻ സാധിക്കില്ലേ?'), ('V', 'wide', 'നിയമപരമായി ആ സമയ പരിധിക്ക് ശേഷം ഓട്ടോമാറ്റിക് മെസ്സേജ് പോകില്ല.'), ('V', 'V', 'അതുകൊണ്ട് വരുന്ന അന്വേഷണങ്ങൾക്ക് ഉടൻ വിവരങ്ങൾ നൽകണം.'), ('A', 'wide', 'സമയം വൈകാതെ മറുപടി നൽകാൻ ശ്രദ്ധിക്കാം.')],
 'സമയപരിധി അറിഞ്ഞ്\nഡിഎം അയക്കൂ', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാമിൽ ഓട്ടോമാറ്റിക് ഡിഎം അയക്കുന്നതിന് 24 മണിക്കൂർ സമയപരിധി ഉണ്ട്. കസ്റ്റമർ മെസ്സേജ് അയച്ച് ഈ സമയത്തിനുള്ളിൽ തന്നെ വിവരങ്ങൾ നൽകണം. ഇതിനെ കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങൾ ഉണ്ടോ?',
 cap_en="Did you know Instagram limits automated DMs to a 24-hour window after the customer's last message? Make sure to respond quickly. Need help setting this up?",
 cap_mg='Instagram DM-n 24 maniikoor limit undo? Customer message ayachu 24 hours-inullil reply kodukkanam. Kooduthal ariyanamo?')

