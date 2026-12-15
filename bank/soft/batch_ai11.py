# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd053', 'trader', 'A', 'teashop', 'കസ്റ്റം സോഫ്റ്റ്വെയർ ആർക്കൊക്കെ വേണം?', [('A', 'wide', 'വിഷ്ണൂ, എല്ലാ ബിസിനസിനും കസ്റ്റം സോഫ്റ്റ്വെയർ വേണോ?'), ('V', 'V', 'അനൂ, എല്ലാവർക്കും അതിന്റെ ആവശ്യം വരുന്നില്ല.'), ('A', 'A', 'പിന്നെ ആർക്കാണ് അത് വേണ്ടത്?'), ('V', 'wide', 'വ്യത്യസ്തമായ പ്രവർത്തനരീതി ഉള്ളവർക്ക് അത് വേണം.'), ('V', 'V', 'ചെറിയ ആവശ്യങ്ങൾക്ക് സാധാരണ ടൂളുകൾ മതിയാകും.'), ('A', 'wide', 'ഞങ്ങളുടെ ആവശ്യം എന്താണെന്ന് നോക്കാം.')],
 'ആവശ്യങ്ങൾ തിരിച്ചറിഞ്ഞ്\nമാത്രം ടൂളുകൾ തിരഞ്ഞെടുക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='എല്ലാ ബിസിനസുകൾക്കും കസ്റ്റം സോഫ്റ്റ്വെയർ ആവശ്യമുണ്ടോ? ആർക്കൊക്കെയാണ് ഇത് യഥാർത്ഥത്തിൽ വേണ്ടത് എന്ന് നോക്കാം.',
 cap_en='Do all businesses need custom software? Find out who actually needs it.',
 cap_mg='Ella business-ukalkkum custom software aavasyamundo? Aarkkokeyanu ithu yatharthathil vendathu ennu nokkam.')

