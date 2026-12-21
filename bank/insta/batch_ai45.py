# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd193', 'clinic', 'B', 'office', 'രാത്രി വന്ന ഡിഎം-ന് ആര് മറുപടി നൽകും?', [('A', 'wide', 'രാഹുലേ, കട അടച്ച ശേഷവും ഇൻസ്റ്റാഗ്രാമിൽ മെസ്സേജുകൾ വരുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, ഓട്ടോമേഷൻ സജ്ജമാക്കിയാൽ ഈ പ്രശ്നം എളുപ്പം പരിഹരിക്കാം.'), ('A', 'A', 'രാത്രിയിലും ഉപഭോക്താക്കൾക്ക് മറുപടി പോകുമോ?'), ('V', 'wide', 'കമന്റുകൾക്കും മെസ്സേജുകൾക്കും കൃത്യമായ മറുപടി തനിയെ പോകും.'), ('V', 'V', 'എന്നാൽ അവസാന സന്ദേശത്തിന് ശേഷം ഇരുപത്തിനാല് മണിക്കൂർ പരിധിയുണ്ട്.'), ('A', 'wide', 'ഇത് സമയം ലാഭിക്കാൻ വളരെ ഉപകാരപ്പെടുമല്ലോ.')],
 'രാത്രിയിലെ അന്വേഷണങ്ങൾക്ക്\nഓട്ടോമാറ്റിക് മറുപടി നൽകാം', topics.CTAS['insta'][0], theme='crm',
 cap_ml='കട അടച്ച സമയത്തും ഇൻസ്റ്റാഗ്രാമിൽ വരുന്ന മെസ്സേജുകൾക്ക് ഓട്ടോമേറ്റഡ് മറുപടി നൽകാം. ഇരുപത്തിനാല് മണിക്കൂർ പരിധി മനസ്സിലാക്കുക.\nഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to handle night DMs on Instagram? Use automation to reply instantly, keeping the 24-hour rule in mind.\nShare this with business owners who need to know.',
 cap_mg='Raathri varunna DMs-nu engane reply kodukkum? Automation upayogichal night aayalum madipoozha mrupadi kodukkaam.\nEe vivaram friendsinu send cheyyoo.')
