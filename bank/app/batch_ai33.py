# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd156', 'nri_business', 'B', 'gulfoffice', 'ഗൾഫിലെ ബിസിനസിന് പിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ നമ്മുടെ കടയ്ക്ക് ആപ്പിന് പകരം പിഡബ്ല്യുഎ മതിയോ?'), ('V', 'V', 'ഷഹാനേ, കസ്റ്റമർക്ക് ഡൗൺലോഡ് ചെയ്യാതെ ബ്രൗസറിലൂടെ ഉപയോഗിക്കാൻ പിഡബ്ല്യുഎ നല്ലതാണ്.'), ('A', 'A', 'ആപ്പിന്റെ അത്രയും ഫീച്ചറുകൾ കിട്ടുമോ?'), ('V', 'wide', 'ഫോൺ നോട്ടിഫിക്കേഷനും വേഗത്തിലുള്ള ലോഡിംഗും പിഡബ്ല്യുഎയിലും കിട്ടും.'), ('V', 'V', 'ആപ്പ് സ്റ്റോറുകളുടെ പെർമിഷൻ കാത്തുനിൽക്കാതെ പെട്ടെന്ന് ലൈവ് ആക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ ആദ്യം പിഡബ്ല്യുഎ ചെയ്തു നോക്കാം.')],
 'ലാളിത്യവും വേഗതയും\nപിഡബ്ല്യുഎ നൽകുന്നു', topics.CTAS['app'][0], theme='crm',
 cap_ml='മൊബൈൽ ആപ്പിന് പകരമായി പിഡബ്ല്യുഎ എങ്ങനെ ഉപയോഗിക്കാം? വിദേശത്തെ ബിസിനസുകൾക്ക് ഇത് വളരെ ഉപകാരപ്രദമാണ്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how PWAs can serve as a lightweight alternative to mobile apps for your business in the Gulf. Comment for details.',
 cap_mg='Mobile appinu pakaram PWA engane upayogikkam? Kooduthal ariyaan comment cheyyu.')
