# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd154', 'coach', 'B', 'classroom', 'രാത്രി വന്ന ഡിഎംസ്ക്ക് ആര് മറുപടി?', [('A', 'wide', 'ആദർശേ, രാത്രി വരുന്ന മെസ്സേജുകൾക്ക് ആര് മറുപടി നൽകും?'), ('V', 'V', 'നിമ്മീ, ഓട്ടോമേഷൻ വഴി ഇതിനൊരു പരിഹാരം കാണാം.'), ('A', 'A', 'എല്ലാത്തിനും ഓട്ടോമാറ്റിക് റിപ്ലൈ കൊടുക്കാമോ?'), ('V', 'wide', 'ചില പരിമിതികൾ ഉണ്ട്, 24 മണിക്കൂർ നിയമം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ആളുകൾ മെസ്സേജ് അയച്ചാൽ മാത്രമേ മറുപടി പോകൂ.'), ('A', 'wide', 'ഇത് സമയലാഭത്തിന് വളരെ നല്ലതാണല്ലോ.')],
 'രാത്രിയും സേവനം ഉറപ്പാക്കൂ.\nഓട്ടോമേഷൻ കൃത്യമായി ഉപയോഗിക്കൂ.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='രാത്രി സമയത്ത് വരുന്ന ഇൻസ്റ്റഗ്രാം സന്ദേശങ്ങൾക്ക് എങ്ങനെ കൃത്യമായി മറുപടി നൽകാം? ഓട്ടോമേഷൻ ടൂളുകൾ എങ്ങനെ സഹായിക്കും എന്ന് നോക്കാം. ഈ വിവരങ്ങൾ ഉപകാരപ്രദമായോ?',
 cap_en='How to handle night time DMs on Instagram automatically. Use official automation tools smartly for your page. Have you tried this feature yet?',
 cap_mg='Rathri varunna DM-nukku engane reply kodukkum? Automation vazhi ithu engane solve cheyyam enn nokku. Ningalude page-il ithu undoo?')
