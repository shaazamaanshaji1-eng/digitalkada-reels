# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd179', 'small_shop', 'B', 'shop', 'PWA എന്നാൽ എന്താണ്?\nലളിതമായി പറയാമോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ പ്രൊഡക്റ്റുകൾ കാണിക്കാൻ PWA ചെയ്യണം എന്ന് കേട്ടു. എന്താണ് സംഭവം?'), ('V', 'V', 'ബിനൂ, നമ്മുടെ വെബ്സൈറ്റ് തന്നെയാണ് PWA. ഫോണിൽ ഒരു ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ പ്ലേ സ്റ്റോറിൽ പോയി ഡൗൺലോഡ് ചെയ്യണോ?'), ('V', 'wide', 'വേണ്ട, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഫോൺ സ്ക്രീനിലേക്ക് മാറ്റാൻ സാധിക്കും.'), ('V', 'V', 'നോട്ടിഫിക്കേഷൻ അയക്കാനും പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ അപ്ഡേറ്റ് ചെയ്യാനും പറ്റും.'), ('A', 'wide', 'എന്നാൽ ബിസിനസ് വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ ഇതും കൂടി നോക്കാം.')],
 'വെബ്സൈറ്റ് ആപ്പ് ആക്കാൻ\nPWA വഴി നോക്കൂ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റും ആപ്പും തമ്മിലുള്ള പ്രധാന വ്യത്യാസങ്ങൾ അറിയണോ? PWA വഴി നിങ്ങളുടെ വെബ്സൈറ്റ് ഫോണിൽ ആപ്പ് പോലെ ഉപയോഗിക്കാം. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Learn how Progressive Web Apps bridge the gap between websites and mobile apps for small businesses. Interested in setting up one?',
 cap_mg='Website-um app-um thammil ulla vyathyasam ariyo? PWA vazhi website phone-il app pole use cheyyam. Kooduthal ariyan aagraham undo?')
