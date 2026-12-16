# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd071', 'delivery_business', 'B', 'office', 'കസ്റ്റമേഴ്സ് ആപ്പ് ഫോണിൽ\nഇൻസ്റ്റാൾ ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ഡെലിവറി ബിസിനസ് തുടങ്ങുമ്പോൾ എല്ലാവരും ആപ്പ് വേണം എന്ന് പറയുന്നുണ്ടല്ലോ.'), ('V', 'V', 'നേഹേ, ആവശ്യമില്ലാതെ ആരും ഒരു ആപ്പും ഫോണിൽ സൂക്ഷിക്കില്ല, അതാണ് സത്യം.'), ('A', 'A', 'അപ്പോൾ വെറുതെ ആപ്പ് ഉണ്ടാക്കിയിട്ട് കാര്യമില്ലേ?'), ('V', 'wide', 'ദിവസവും ഉപയോഗമുള്ള സർവീസ് ആണെങ്കിൽ മാത്രമേ ആളുകൾ ഡൗൺലോഡ് ചെയ്യൂ.'), ('V', 'V', 'അല്ലാത്തവർക്ക് വെബ്സൈറ്റ് വഴിയോ പി ഡബ്ല്യു എ വഴിയോ ഓർഡർ ചെയ്യാൻ എളുപ്പമാണ്.'), ('A', 'wide', 'അപ്പോൾ എൻ്റെ ബിസിനസ്സിന് ഏതാണ് വേണ്ടതെന്ന് ആദ്യം നോക്കണം അല്ലേ?')],
 'ആവശ്യം നോക്കി മാത്രം\nആപ്പ് പ്ലാൻ ചെയ്യൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് ഒരു മൊബൈൽ ആപ്പ് ആവശ്യമുണ്ടോ? കസ്റ്റമേഴ്സ് അത് ഇൻസ്റ്റാൾ ചെയ്യുമോ എന്ന് ചിന്തിച്ചിട്ടുണ്ടോ? അനാവശ്യമായി ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. നിങ്ങളുടെ ബിസിനസ് മോഡൽ അനുസരിച്ചാണോ ആപ്പ് വേണ്ടതെന്ന് എങ്ങനെ തീരുമാനിക്കാം?',
 cap_en="Do your customers really need to install your app? Learn how to decide between a mobile app and a website for your business. Most people won't keep an app they don't use daily. Is an app right for you?",
 cap_mg='Ningalude businessinu mobile app aavashyamundo? Customers athu install cheyyumo ennu chinthichittundo? Anavashyamayi app nirmikkunnathinu munpu ee karyangal shradhikkoo.')

duo('apd072', 'startup_founder', 'B', 'cafe', 'ആപ്പ് ചെയ്യുന്നതിന് മുൻപ്\nഈ 5 ചോദ്യങ്ങൾ ചോദിക്കൂ', [('A', 'wide', 'റോഷാ, പുതിയ സ്റ്റാർട്ടപ്പിന് വേണ്ടി ഒരു ആപ്പ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ആൽവിനേ, നല്ലതാണ്, പക്ഷെ തുടങ്ങുന്നതിന് മുൻപ് അഞ്ച് കാര്യങ്ങൾ കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'അതെന്തൊക്കെയാണ്? മെയിൻ ആയിട്ട് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഫോണിലെ ഫീച്ചറുകൾ ആവശ്യമുണ്ടോ, കസ്റ്റമർ എത്ര തവണ ആപ്പ് ഉപയോഗിക്കും എന്നിവ നോക്കണം.'), ('V', 'V', 'പിന്നെ ആപ്പിന്റെ ഡിസൈൻ, സെക്യൂരിറ്റി, അപ്ഡേറ്റ് രീതി എന്നിവയും ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഇതൊന്നും ചിന്തിക്കാതെ ആപ്പ് ചെയ്യാൻ തുടങ്ങിയാൽ പണി കിട്ടും അല്ലേ?')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ\nവ്യക്തത വരുത്തൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='ഒരു മൊബൈൽ ആപ്പ് നിർമ്മിക്കാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? അതിന് മുൻപ് നിങ്ങൾ ചോദിക്കേണ്ട 5 പ്രധാന ചോദ്യങ്ങൾ ഇതാ. വെറുതെ ഒരു ആപ്പ് ഉണ്ടാക്കുന്നതിന് പകരം ബിസിനസ്സിന് ഗുണകരമാകുന്നത് എങ്ങനെ എന്ന് നോക്കാം. കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ.',
 cap_en="Planning to build a mobile app for your startup? Here are 5 essential questions you must ask before you start. Don't build an app without understanding these key factors. Watch to learn more.",
 cap_mg='Oru mobile app nirmikkan plan cheyyunundo? Athinu munpu ningal chodikenda 5 pradhana chodyangal itha. Veruthe oru app undakkunnathinu pakaram businessinu gunakaramakunnathu engane?')
