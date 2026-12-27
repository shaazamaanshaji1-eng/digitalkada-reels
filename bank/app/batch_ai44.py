# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd210', 'nri_business', 'A', 'gulfoffice', 'ആപ്പ് ഫീച്ചറുകൾ എങ്ങനെ തീരുമാനിക്കാം?', [('A', 'wide', 'ആസിഫേ, ആപ്പിലെ ഫീച്ചറുകൾ എങ്ങനെ തീരുമാനിക്കണം?'), ('V', 'V', 'ഷഹാനേ, നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ അനുസരിച്ചാണ് ഇത്.'), ('A', 'A', 'എല്ലാവർക്കും ഒരേ ഫീച്ചർ മതിയോ?'), ('V', 'wide', 'അല്ല, ഓരോ പ്രൊജക്റ്റും വ്യത്യസ്തമാണ്.'), ('V', 'V', 'ആവശ്യമുള്ള ഫീച്ചറുകൾ മാത്രം തിരഞ്ഞെടുക്കുക.'), ('A', 'wide', 'ഇത് കൃത്യമായി മനസ്സിലായി.')],
 'പുതിയ ഷോപ്പ്\nതുടങ്ങുന്ന കൂട്ടുകാരന്\nഇത് അയച്ചു കൊടുക്കൂ.', topics.CTAS['app'][0], theme='faq',
 cap_ml='ബിസിനസ് ആപ്പ് ഫീച്ചറുകൾ എങ്ങനെ പ്ലാൻ ചെയ്യണം? പുതിയ ഷോപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to plan business app features? Send this to a friend starting a new shop.',
 cap_mg='Business app features engane plan cheyyanam? Puthiya shop thudangunna kuttukaranu ithu ayachu kodukku.')

