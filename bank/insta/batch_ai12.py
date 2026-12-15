# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd052', 'coach', 'B', 'classroom', 'രാത്രി വന്നവർക്ക് എങ്ങനെ മറുപടി?', [('A', 'wide', 'ആദർശേ, രാത്രി വരുന്ന ഡിഎമ്മുകൾക്ക് എങ്ങനെയാണ് മറുപടി കൊടുക്കുന്നത്?'), ('V', 'V', 'നിമ്മീ, ഓട്ടോമേഷൻ സെറ്റ് ചെയ്താൽ സമയം നോക്കാതെ റിപ്ലൈ പോകും.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും പ്രത്യേക ലിമിറ്റ് ഉണ്ടോ?'), ('V', 'wide', 'അവർ മെസ്സേജ് അയച്ച സമയം മുതൽ ഇരുപത്തിനാല് മണിക്കൂർ ആണ് ലിമിറ്റ്.'), ('V', 'V', 'അതിന് ശേഷം മാൻവലായി റിപ്ലൈ ചെയ്യേണ്ടി വരും.'), ('A', 'wide', 'ഇത് രാത്രിയിലെ ജോലികൾ എളുപ്പമാക്കുമല്ലോ.')],
 'സമയം നോക്കാതെ\nമറുപടി നൽകാം.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='രാത്രി വരുന്ന ഡിഎമ്മുകൾക്ക് ഓട്ടോമേഷൻ വഴി മറുപടി നൽകാം. ഇരുപത്തിനാല് മണിക്കൂർ സമയപരിധി മനസ്സിലാക്കി ചെയ്യുക. ഇത് നിങ്ങളുടെ സമയം ലാഭിക്കും.',
 cap_en='How to reply to DMs at night? Use automation within the twenty four hour limit. Share this with other business owners.',
 cap_mg='Raathri varunna DM-nukku engane reply kodukkum? Automation upayogikkuka. Ithu 24 manikkoor limit-il cheyyuka.')
