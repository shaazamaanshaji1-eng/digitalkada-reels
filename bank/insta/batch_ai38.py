# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd167', 'shop_owner', 'B', 'shop', 'കമന്റ് ചെയ്താൽ എങ്ങനെ ഡിഎം അയക്കാം?', [('A', 'wide', 'സുരേഷേ, കമന്റ് ഇട്ടയുടൻ ഡിഎം വരുന്നത് എങ്ങനെയാണ്?'), ('V', 'V', 'ബിനൂ, ഇൻസ്റ്റഗ്രാമിന്റെ ഒഫീഷ്യൽ എപിഐ വഴി ഇത് ചെയ്യാം.'), ('A', 'A', 'അത് ചെയ്യാൻ എന്തെങ്കിലും പ്രത്യേക നിയമങ്ങൾ ഉണ്ടോ?'), ('V', 'wide', 'കമന്റ് ചെയ്തവർക്ക് മാത്രമേ മറുപടി അയക്കാൻ പറ്റൂ.'), ('V', 'V', 'അതുപോലെ അവസാന മെസ്സേജ് കഴിഞ്ഞ് ഇരുപത്തിനാല് മണിക്കൂർ.'), ('A', 'wide', 'ഞാൻ ഇത് ഒഫീഷ്യൽ ടൂൾ ഉപയോഗിച്ച് നോക്കാം.')],
 'ഒഫീഷ്യൽ ടൂൾ മാത്രം\nഉപയോഗിക്കുക', topics.CTAS['insta'][0], theme='faq',
 cap_ml='കമന്റ് ചെയ്താൽ ഓട്ടോമാറ്റിക്കായി ഡിഎം വരുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ഒഫീഷ്യൽ എപിഐ വഴി ഇത് സുരക്ഷിതമായി ചെയ്യാം.',
 cap_en='Learn how to setup automatic DMs for comments safely using official API tools.',
 cap_mg='Koment cheythal automatic aayi DM varunnathu engane enn nokkam. Official API vazhi ithu cheyyam.')
