# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd127', 'startup', 'A', 'office', 'Play Store ഇല്ലാതെ ആപ്പ് പോലെയോ?', [('A', 'wide', 'രാഹുലേ, പ്ലേ സ്റ്റോറിൽ അപ്\u200cലോഡ് ചെയ്യാതെ കസ്റ്റമേഴ്സിന് ആപ്പ് നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, ബ്രൗസർ ലിങ്ക് വഴി നേരിട്ട് ഫോണിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും പ്രത്യേക അനുമതികൾ വേണോ?'), ('V', 'wide', 'സ്റ്റോർ അപ്രൂവലുകൾക്കായി കാത്തിരിക്കേണ്ടി വരില്ലെന്നതാണ് ഇതിന്റെ മെച്ചം.'), ('V', 'V', 'ഒരൊറ്റ കോഡ് വഴി എല്ലാ ഡിവൈസുകളിലും ഇത് എളുപ്പത്തിൽ പ്രവർത്തിക്കും.'), ('A', 'wide', 'ഇത് സമയം വളരെ ലാഭിച്ചു തരും.')],
 'സ്റ്റോർ അനുമതികൾ ഇല്ലാതെ\nനേരിട്ട് കസ്റ്റമറിലേക്ക് എത്താം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ കസ്റ്റമേഴ്സിന് ആപ്പ് എങ്ങനെ നൽകാം? ഈ സാങ്കേതിക വിദ്യ മനസ്സിലാക്കൂ.',
 cap_en='How to deliver a mobile app experience directly from the browser without app store waiting times. Learn how this works.',
 cap_mg='Play store approval illathe customers-nu app engane nalkan? Ee sankethika vidhya manassilakku.')

