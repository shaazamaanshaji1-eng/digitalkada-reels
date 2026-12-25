# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd130', 'trader', 'A', 'teashop', 'കസ്റ്റം സോഫ്റ്റ്വെയർ നിർബന്ധമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, എല്ലാ ബിസിനസിനും കസ്റ്റം സോഫ്റ്റ്വെയർ നിർബന്ധമാണോ?'), ('V', 'V', 'അനൂ, അല്ല, നിങ്ങളുടെ ആവശ്യം എന്താണെന്ന് അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'എപ്പോഴാണ് അത് ആവശ്യമായി വരുന്നത്?'), ('V', 'wide', 'പ്രത്യേക രീതിയിലുള്ള ജോലികൾ ചെയ്യുമ്പോൾ.'), ('V', 'V', 'റെഡിമെയ്ഡ് ടൂളുകൾ പോരാതെ വരുമ്പോൾ.'), ('A', 'wide', 'അത് മനസ്സിലാക്കാൻ എളുപ്പമാണ്.')],
 'ആവശ്യത്തിനനുസരിച്ച് മാത്രം\nസോഫ്റ്റ്വെയർ തിരഞ്ഞെടുക്കുക.', topics.CTAS['soft'][0], theme='crm',
 cap_ml='എല്ലാ ബിസിനസിനും കസ്റ്റം സോഫ്റ്റ്വെയർ ആവശ്യമുണ്ടോ എന്ന് അറിയാം.',
 cap_en="Does every business really need a custom software? Let's find out.",
 cap_mg='Ella businessinum custom software venamo ennu ariyuka.')
