# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd177', 'handmade_seller', 'B', 'cafe', 'ഹാൻഡ്മെയ്ഡ് സെയിലർക്ക് വെബ്സൈറ്റ്', [('A', 'wide', 'റോഷാ, ഹാൻഡ്മെയ്ഡ് ഉൽപ്പന്നങ്ങൾക്ക് വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'ആൽവിനേ, അതെ, സ്വന്തം ബ്രാൻഡ് ഐഡന്റിറ്റി പ്രദർശിപ്പിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'A', 'ഇൻസ്റ്റഗ്രാം മാത്രം പോരെ?'), ('V', 'wide', 'ഇൻസ്റ്റഗ്രാം ട്രാഫിക്ക് ഉണ്ടാക്കും, പക്ഷേ സ്വന്തം ഡാറ്റ ഇല്ല.'), ('V', 'V', 'വെബ്സൈറ്റിൽ നിങ്ങൾക്ക് കസ്റ്റമർ വിവരങ്ങൾ മറഞ്ഞിരിക്കും.'), ('A', 'wide', 'വെബ്സൈറ്റ് ഉണ്ടാക്കി ബ്രാൻഡ് ശക്തമാക്കാം.')],
 'സ്വന്തം പിന്തുണ\nസ്വന്തം വളർച്ച', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഹാൻഡ്മെയ്ഡ് ബിസിനസിന് വെബ്സൈറ്റ് ബ്രാൻഡ് ശക്തമാക്കും. നിങ്ങളുടെ പ്ലാൻ എന്താണ്? അറിയിക്കൂ.',
 cap_en='Website strengthens your handmade brand. What is your plan? Tell us.',
 cap_mg='Handmade business ku website brand shaktamakkum. Ninge plan entha?')
