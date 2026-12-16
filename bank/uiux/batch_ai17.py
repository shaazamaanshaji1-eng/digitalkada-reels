# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd078', 'app_owner', 'B', 'hotellobby', 'എന്തുകൊണ്ട് ആപ്പ് ടൈംലൈൻ മാറുന്നു?', [('A', 'wide', 'ജെയ്സൺ, എന്തുകൊണ്ട് ആപ്പ് ടൈംലൈൻ മാറുന്നു?'), ('V', 'V', 'നീതൂ, ഫീച്ചറുകൾ കൂടുന്നതനുസരിച്ച് സമയം മാറും.'), ('A', 'A', 'അതറിയാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ആദ്യം തന്നെ സ്ക്രീനുകളുടെ എണ്ണം തിട്ടപ്പെടുത്തുക.'), ('V', 'V', 'ഹോസ്റ്റിംഗ് ആവശ്യങ്ങളും പരിശോധിക്കുക.'), ('A', 'wide', 'ഇത് എന്റെ ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ടൈംലൈൻ മാറും\nഫീച്ചറുകൾ നോക്കുക', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പിന്റെ ടൈംലൈനും ഫീച്ചറുകളും ഓരോ പ്രൊജക്റ്റിനും വ്യത്യസ്തമായിരിക്കും. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='App timelines and features vary by project. Send this to your friend who is planning an app.',
 cap_mg='App timelineum featuresum projectin anuserichu maarum. Ee vivaram suhruthinu ayachu kodukkoo.')

