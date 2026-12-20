# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd168', 'shop_owner', 'A', 'shop', 'കമന്റ് ചെയ്താൽ ഡിഎം\nവരുമെന്ന് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, കമന്റ് ചെയ്താൽ എങ്ങനെ\nഡിഎം വരും?'), ('V', 'V', 'ബിനൂ, ഒഫീഷ്യൽ ടൂളുകൾ വഴി\nഇത് ചെയ്യാം.'), ('A', 'A', 'അത് സേഫ് ആണോ?'), ('V', 'wide', 'മെറ്റയുടെ അനുമതിയുള്ള\nഎപിഐ ഉപയോഗിക്കണം.'), ('V', 'V', 'നിയമപരമായി അക്കൗണ്ട്\nസുരക്ഷിതമായി വെക്കാം.'), ('A', 'wide', 'ഞാൻ ഇത് ഇന്ന് തന്നെ\nശ്രദ്ധിച്ചു നോക്കാം.')],
 'ഒഫീഷ്യൽ ടൂളുകൾ മാത്രം\nഉപയോഗിക്കുക സുഹൃത്തേ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='കമന്റ് വഴി ഡിഎം അയക്കുന്നത് ഒഫീഷ്യൽ ടൂളുകൾ വഴി സുരക്ഷിതമായി ചെയ്യാം. നിയമപരമായ രീതികൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='You can safely send DMs through comments using official tools. Do you know the legal ways to do this?',
 cap_mg='Koment vazhi DM ayakkunnathu official tools vazhi safe ayi cheyyam. Legal methods ariyo?')
