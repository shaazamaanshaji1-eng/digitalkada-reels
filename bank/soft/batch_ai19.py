# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd081', 'trader', 'A', 'teashop', 'സ്മാൾ ബിസിനസിന് സ്വന്തം ആപ്പ് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, സ്മാൾ ബിസിനസിന് സ്വന്തം ആപ്പ് വേണോ?'), ('V', 'V', 'അനൂ, ആവശ്യങ്ങൾ അനുസരിച്ച് അത് തീരുമാനിക്കാം.'), ('A', 'A', 'എപ്പോഴാണ് അത് ആവശ്യം വരുന്നത്?'), ('V', 'wide', 'ഓർഡറുകളും സ്റ്റോക്കും കൂടുമ്പോൾ.'), ('V', 'V', 'ബിസിനസ് രീതികൾ എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് ആലോചിച്ചു നോക്കാം.')],
 'ആവശ്യങ്ങൾ അറിഞ്ഞ്\nതീരുമാനങ്ങൾ എടുക്കുക.', topics.CTAS['soft'][0], theme='faq',
 cap_ml='ചെറിയ ബിസിനസുകൾക്ക് സ്വന്തമായി ആപ്പ് ആവശ്യമുണ്ടോ? അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='Do small businesses need their own app? Find out how to decide.',
 cap_mg='Small business-ukalkku thantha oru app venamo? Nokku epol theerumanikkam.')
