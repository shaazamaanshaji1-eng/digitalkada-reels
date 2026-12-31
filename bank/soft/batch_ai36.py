# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd172', 'manufacturer', 'B', 'teashop', 'റെഡിമെയ്ഡ് വേണോ അതോ\nകസ്റ്റം സോഫ്റ്റ്വെയർ ചെയ്യണമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഫാക്ടറിയിലെ നിർമ്മാണത്തിന് ഏത് തരം സോഫ്റ്റ്വെയറാണ് വാങ്ങേണ്ടത്?'), ('V', 'V', 'അനൂ, സാധാരണ ആവശ്യങ്ങൾക്ക് വിപണിയിൽ ഉള്ള റെഡിമെയ്ഡ് ടൂളുകൾ മതിയാകും.'), ('A', 'A', 'കസ്റ്റം പണിയേണ്ട അവസ്ഥ എപ്പോഴാണ് വരുന്നത്?'), ('V', 'wide', 'നിങ്ങളുടെ നിർമ്മാണ രീതികളും സ്റ്റോക്ക് കണക്കുകളും വളരെ വ്യത്യസ്തമാണെങ്കിൽ കസ്റ്റം വേണം.'), ('V', 'V', 'നിലവിലെ പ്രവർത്തന രീതിക്ക് അനുസരിച്ച് സിസ്റ്റം മാറ്റിയെടുക്കാൻ ഇതിലൂടെ സാധിക്കും.'), ('A', 'wide', 'ഞങ്ങളുടെ രീതികൾ കൃത്യമായി വിലയിരുത്തി തീരുമാനിക്കാം.')],
 'രീതികൾ മാത്രം നോക്കി\nതീരുമാനങ്ങൾ എടുക്കൂ.', topics.CTAS['soft'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് റെഡിമെയ്ഡ് ആപ്പുകൾ മതിയോ അതോ കസ്റ്റം വെബ് ആപ്പ് വേണമോ? നിലവിലെ സ്റ്റോക്കും ഓർഡറുകളും കൈകാര്യം ചെയ്യുന്ന പ്രോസസ് അടിസ്ഥാനമാക്കി ഇത് തീരുമാനിക്കാം. ഏതാണ് നിങ്ങൾക്ക് അനുയോജ്യം?',
 cap_en='Choosing between ready-made software and custom web apps for your business. It all depends on your unique process. Which one suits your setup?',
 cap_mg='Ready-made software vs custom software: eethaanu nallath? Ningalude business process nokki mathram theerumanikkuka. Ningalkku eethaanu aavashyam?')
