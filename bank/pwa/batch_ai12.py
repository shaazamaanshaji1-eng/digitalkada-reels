# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd046', 'service_business', 'A', 'office', 'ഐഫോണിൽ പുഷ് നോട്ടിഫിക്കേഷൻ വരുമോ?', [('A', 'wide', 'രാഹുലേ, പിഡബ്ല്യുഎ സിസ്റ്റം ഐഫോൺ ഉപയോഗിക്കുന്നവർക്ക് നടക്കുമോ?'), ('V', 'V', 'നേഹേ, ഐഒഎസ് 16.4 മുതൽ ഇൻസ്റ്റാൾ ചെയ്ത പിഡബ്ല്യുഎയിൽ പുഷ് നോട്ടിഫിക്കേഷൻ കിട്ടും.'), ('A', 'A', 'ആൻഡ്രോയിഡിലും ഇത് നടക്കുമോ?'), ('V', 'wide', 'അതെ, രണ്ട് ടൈപ്പ് ഫോണിലും ഒരുപോലെ വർക്ക് ചെയ്യും.'), ('V', 'V', 'പ്ലാറ്റ്\u200cഫോം വ്യത്യാസമില്ലാതെ ഒരൊറ്റ കോഡ് ബിസിനസിന് മതിയാകും.'), ('A', 'wide', 'അപ്പോൾ സർവീസ് ബിസിനസിന് ഇത് സേഫ് ആണ്.')],
 'ഐഫോണിലും ആൻഡ്രോയിഡിലും\nഒരുപോലെ സുരക്ഷിതം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഐഫോണിൽ നോട്ടിഫിക്കേഷൻ കിട്ടുമോ എന്ന് ആലോചിച്ചു വിഷമിക്കേണ്ട. പിഡബ്ല്യുഎ വെബ്സൈറ്റ് ആപ്പ് വഴി സന്ദേശങ്ങൾ അയക്കാം. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Wondering if PWAs work smoothly on iPhones? With modern iOS support, web push notifications work seamless across devices. Send us a message.',
 cap_mg='iPhone-il notification kittumo enn aalochikkenda. PWA vazhi push notification ayakkaam. Kooduthal ariyaam.')
