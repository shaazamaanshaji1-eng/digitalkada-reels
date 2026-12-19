# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd086', 'trader', 'B', 'teashop', 'എല്ലാ ബിസിനസ്സിനും\nസ്വന്തം സോഫ്റ്റ്വെയർ വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ ചെറിയ കടയ്ക്ക് ഒരു കസ്റ്റം ആപ്പ് വേണമെന്ന് സുഹൃത്ത് പറഞ്ഞു, ഇത് നിർബന്ധമാണോ?'), ('V', 'V', 'അനൂ, നിങ്ങളുടെ ബിസിനസ്സ് സാധാരണ രീതിയിലാണെങ്കിൽ മാർക്കറ്റിലെ ചെറിയ ടൂളുകൾ മതിയാകും.'), ('A', 'A', 'എപ്പോഴാണ് അപ്പോൾ ഒരു കസ്റ്റം സിസ്റ്റം ആവശ്യമായി വരുന്നത്?'), ('V', 'wide', 'മറ്റൊരിടത്തും ഇല്ലാത്ത പ്രത്യേക ഫീച്ചറുകൾ നിങ്ങളുടെ ബിസിനസ്സിന് വേണമെന്നുണ്ടെങ്കിൽ മാത്രം.'), ('V', 'V', 'ആവശ്യം ഇല്ലാതെ ഇത്തരം കാര്യങ്ങളിൽ പണം ചിലവാക്കേണ്ടതില്ല.'), ('A', 'wide', 'അത് നന്നായി, ആവശ്യമില്ലാതെ പണി തുടങ്ങണ്ടല്ലോ.')],
 'ആവശ്യം ഉണ്ടെങ്കിൽ\nമാത്രം മതി', topics.CTAS['soft'][0], theme='faq',
 cap_ml='എല്ലാ ബിസിനസ്സുകൾക്കും കസ്റ്റം സോഫ്റ്റ്വെയർ ആവശ്യമുണ്ടോ? ഇല്ല എന്നതാണ് സത്യം. നിങ്ങളുടെ ബിസിനസ്സ് ആവശ്യങ്ങൾ മനസ്സിലാക്കി മാത്രം ഇത്തരം തീരുമാനങ്ങൾ എടുക്കുക. പണം വെറുതെ കളയരുത്.',
 cap_en="Does every business need custom software? Not necessarily. Choose custom solutions only if your business process is unique and can't be handled by ready-made tools. Be smart with your choices.",
 cap_mg='Ella business-inum custom software venamo? Ningalude business avashyam anusarichu mathram ithu theerumanikkuka. Ithu ningalkku upakarapedumo?')
