# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd176', 'delivery_business', 'B', 'office', 'കസ്റ്റമർ ആപ്പ് ഫോണിൽ വെച്ചിരിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ഡെലിവറി ബിസിനസിന് പുതിയ ആപ്പ് ചെയ്യണം, ആളുകൾ ഇൻസ്റ്റാൾ ചെയ്യുമോ?'), ('V', 'V', 'നേഹേ, എന്നും ആവശ്യമുള്ള സേവനമാണെങ്കിൽ മാത്രം ആളുകൾ ആപ്പ് ഫോണിൽ വെക്കും.'), ('A', 'A', 'അല്ലെങ്കിൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'പെട്ടെന്ന് ഓർഡർ ചെയ്യാൻ വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ ആണ് നല്ലത്.'), ('V', 'V', 'സ്ഥിരം ഉപയോഗമില്ലെങ്കിൽ ആളുകൾ ആപ്പ് അൺഇൻസ്റ്റാൾ ചെയ്യാൻ സാധ്യത കൂടുതലാണ്.'), ('A', 'wide', 'എന്നാൽ ആദ്യം വെബ് പോർട്ടൽ പ്ലാൻ ചെയ്യാം.')],
 'ആവശ്യം നോക്കി\nആപ്പ് ചെയ്യുക', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഡെലിവറി ബിസിനസിന് ആപ്പ് വേണോ വെബ്സൈറ്റ് മതിയോ എന്ന് എങ്ങനെ തീരുമാനിക്കും? കസ്റ്റമർ ദിവസവും ഉപയോഗിക്കുന്ന സേവനമാണെങ്കിൽ മാത്രം ആപ്പ് പ്ലാൻ ചെയ്യുക. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം?',
 cap_en='Should you build an app or website for your delivery business? Plan an app only if customers use your service daily. Which one fits your business?',
 cap_mg='Delivery business-inu app veno website mathiyo enn engane theerumanikkum? Customer divasavum upayogikkunna sevanamanenkil mathram app plan cheyyuka. Ningalude business-inu edhanu anuyojyam?')

duo('apd177', 'institute', 'A', 'classroom', 'പ്ലേ സ്റ്റോറിൽ ആപ്പ് എങ്ങനെ എത്തും?', [('A', 'wide', 'ആദർശേ, ഇൻസ്റ്റിറ്റ്യൂട്ടിലെ വിദ്യാർത്ഥികൾക്കായി ആപ്പ് ചെയ്യുമ്പോൾ പ്ലേ സ്റ്റോറിൽ എങ്ങനെ ഇടും?'), ('V', 'V', 'നിമ്മീ, ആൻഡ്രോയിഡ് ആപ്പിനായി ഗൂഗിൾ പ്ലേയിൽ ഡെവലപ്പർ രജിസ്ട്രേഷൻ ചെയ്യണം.'), ('A', 'A', 'ഐഫോൺ ആപ്പ് ആണെങ്കിലോ?'), ('V', 'wide', 'ആപ്പിൾ ആപ്പ് സ്റ്റോറിൽ മെമ്പർഷിപ്പ് വേറെ തന്നെ എടുക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'രണ്ട് സ്റ്റോറുകളും ആപ്പ് പരിശോധിച്ച് അനുമതി നൽകിയ ശേഷമേ പബ്ലിഷ് ആകൂ.'), ('A', 'wide', 'ഈ സ്റ്റെപ്പുകൾ മനസ്സിലാക്കി പ്ലാൻ ചെയ്യാം.')],
 'സ്റ്റോർ നിയമങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['app'][0], theme='new',
 cap_ml='പ്ലേ സ്റ്റോറിലും ആപ്പ് സ്റ്റോറിലും ആപ്പ് പബ്ലിഷ് ചെയ്യുന്നത് എങ്ങനെ? ആൻഡ്രോയിഡിനും ഐഫോണിനും വേറെ വേറെ സ്റ്റോർ അക്കൗണ്ടുകൾ ആവശ്യമാണ്. ആപ്പ് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='How to publish an app on Play Store and App Store? Separate store accounts are required for Android and iOS. Share this with friends planning an app.',
 cap_mg='Play Store-ilum App Store-ilum app publish cheyyunnath engane? Android-inum iPhone-inum mever mevere store accountukal aavashyamanu. App plan cheyyunna suhruthukkalkku share cheyyu.')

duo('apd179', 'startup_founder', 'A', 'hotellobby', 'ആപ്പ് ബജറ്റ് എങ്ങനെ തീരുമാനിക്കാം?', [('A', 'wide', 'ജെയ്സൺ, ബിസിനസ് ആപ്പ് ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങളാണ് നിർണ്ണായകമാകുന്നത്?'), ('V', 'V', 'നീതൂ, ആപ്പിലെ സ്ക്രീനുകളുടെ എണ്ണവും ഉൾപ്പെടുത്തുന്ന ഫീച്ചറുകളുമാണ് പ്രധാനം.'), ('A', 'A', 'സ്റ്റോർ അക്കൗണ്ടുകൾ വേറെ വേണമല്ലേ?'), ('V', 'wide', 'അതെ, പ്ലേ സ്റ്റോറിലും ആപ്പ് സ്റ്റോറിലും അക്കൗണ്ടുകൾ ആവശ്യമാണ്.'), ('V', 'V', 'ഇവയ്ക്ക് പുറമെ വർഷാന്ത മെയിന്റനൻസും ആവശ്യമായി വരും.'), ('A', 'wide', 'ഇക്കാര്യങ്ങൾ ഡെവലപ്പറോ മുൻകൂട്ടി ചോദിക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='മൊബൈൽ ആപ്പ് നിർമ്മിക്കാൻ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. സ്ക്രീനുകളുടെ എണ്ണവും ആവശ്യമായ ഫീച്ചറുകളുമാണ് ഇത് തീരുമാനിക്കുന്നത്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Things to consider when planning a mobile app. The number of screens and required features decide the scope. Send this to a friend starting a new business.',
 cap_mg='Mobile app nirmikkan plan cheyyumbol shraddhikkenda karyangal. Screenukalude ennavum aavashyamaya featureukalumanu ithu theerumanikkunnath. Puthiya business thudangunna koottukaranu ayakkanam.')
