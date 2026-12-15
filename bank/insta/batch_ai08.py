# insta: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd031', 'clinic', 'A', 'office', 'രാത്രി വന്നവർക്ക് എങ്ങനെ എത്തും?', [('A', 'wide', 'രാഹുലേ, രാത്രി വന്നവർക്ക് എങ്ങനെ എത്തും?'), ('V', 'V', 'നേഹേ, 24 മണിക്കൂർ അകത്തേക്ക് ഓട്ടോമേറ്റഡ് മറുപടി.'), ('A', 'A', 'അത് എപ്പോൾ വരെ പ്രവർത്തിക്കും?'), ('V', 'wide', 'അവസാന സന്ദേശത്തിൽ നിന്ന് 24 മണിക്കൂർ മാത്രം.'), ('V', 'V', 'ഈ ലിമിറ്റ് മറന്ന് കഴിഞ്ഞാൽ അത് നിർത്തും.'), ('A', 'wide', 'ഈ തീയതികൾ എൻടർ ചെയ്ത് സെറ്റപ്പ് ചെയ്യാം.')],
 '24 മണിക്കൂർ\nലിമിറ്റ് മറക്കരുത്', topics.CTAS['insta'][0], theme='new',
 cap_ml='Instagram DM automation 24 മണിക്കൂർ മാത്രം പ്രവർത്തിക്കും. ഇത് അവസാന സന്ദേശത്തിൽ നിന്ന് ആരംഭിക്കുന്നു. നിങ്ങളുടെ സമയം ശ്രദ്ധിക്കുന്നുണ്ടോ?',
 cap_en='Instagram DM automation works for 24 hours only. It starts from the last message. Are you mindful of time?',
 cap_mg='Instagram DM automation 24 hours maadhum. Athu last message-ninu arambikkunnu. Ningen time mind aayirunnu ah?')

duo('igd032', 'coach', 'A', 'cafe', 'കോഴ്സുകൾക്കായി DM വന്നാൽ എങ്ങനെ?', [('A', 'wide', 'റോഷാ, കോഴ്സുകൾക്കായി DM വന്നാൽ എങ്ങനെ?'), ('V', 'V', 'ആൽവിനേ, ഒരു കീവേഡ് കമന്റ് ചെയ്തിയാൽ ഡിഎം വരും.'), ('A', 'A', 'എല്ലാവർക്കും ഒരേ മറുപടി?'), ('V', 'wide', 'അല്ലാ, കീവേഡ് അനുസരിച്ച് വ്യത്യസ്ത മറുപടികൾ.'), ('V', 'V', ''), ('A', 'wide', 'നാളെ മുതൽ കീവേഡ് സെറ്റപ്പ് ചെയ്യാം.')],
 'കീവേഡ് കമന്റ്\nഡിഎം ലഭിക്കും', topics.CTAS['insta'][0], theme='crm',
 cap_ml='Instagram automation വഴി കീവേഡ് കമന്റ് ചെയ്താൽ ഡിഎം ലഭിക്കും. ഇത് ബിസിനസുകാർക്ക് സഹായിക്കുന്നു. നിങ്ങളുടെ കീവേഡ് തീരുമാനിച്ചോ?',
 cap_en='Via Instagram automation, commenting a keyword gets a DM. It helps business owners. Have you decided your keyword?',
 cap_mg='Instagram automation vazhi keyword comment cheythaal DM labikkum. Idhu business owners-ku sahayikkunnu. Ningen keyword decide aayirunnu ah?')

duo('igd033', 'service_business', 'B', 'gulfoffice', 'ഗൾഫിൽ നിന്ന് എങ്ങനെ മറുപടി?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ നിന്ന് എങ്ങനെ മറുപടി?'), ('V', 'V', 'ഷഹാനേ, ഓട്ടോമേറ്റഡ് ഡിഎം സമയം ലാഭിക്കും.'), ('A', 'A', 'നേരം വൈകുന്നേരം സമയം?'), ('V', 'wide', 'ഓരോ ദിവസവും 24 മണിക്കൂർ പ്രവർത്തിക്കും.'), ('V', 'V', 'അത് നിങ്ങളുടെ സമയമല്ല, കോഡിന്റെ സമയം.'), ('A', 'wide', 'നാളെ മുതൽ ഓട്ടോമേഷൻ സെറ്റപ്പ് ചെയ്യാം.')],
 'സമയം ലാഭിക്കുക\nഓട്ടോമേഷനുമായി', topics.CTAS['insta'][0], theme='new',
 cap_ml='Instagram automation സമയം ലാഭിക്കും. 24 മണിക്കൂർ പ്രവർത്തിക്കുന്ന ഡിഎം റിപ്ലൈ. നിങ്ങളുടെ സമയം എവിടെ?',
 cap_en='Instagram automation saves time. 24-hour working DM replies. Where is your time?',
 cap_mg='Instagram automation time labhikkum. 24-hour working DM replies. Ningen time evide?')
