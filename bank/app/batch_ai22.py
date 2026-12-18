# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd099', 'clinic', 'B', 'cafe', 'ഐഫോൺ ആപ്പ് ഇടാൻ കൂടുതൽ കടമ്പകൾ ഉണ്ടോ?', [('A', 'wide', 'റോഷാ, ആൻഡ്രോയിഡിൽ ആപ്പ് ഇട്ടതുപോലെ ഐഫോണിലും ഇടാമോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, ഐഫോൺ ആപ്പ് സ്റ്റോറിന് വേറെ രീതികളാണ്.'), ('A', 'A', 'അതിൽ എന്തൊക്കെയാണ് പ്രധാന വ്യത്യാസം?'), ('V', 'wide', 'ആപ്പിളിന്റെ ഡെവലപ്പർ മെമ്പർഷിപ്പ് വർഷാവർഷം എടുക്കണം.'), ('V', 'V', 'അവരുടെ കർശനമായ പരിശോധനകൾ പാസാകുകയും വേണം.'), ('A', 'wide', 'അപ്പോൾ രണ്ടിനും പ്ലാനിങ് മാറ്റിപ്പിടിക്കണം.')],
 'ഐഫോൺ ആപ്പിന്\nപ്രത്യേക പ്ലാനിങ് വേണം.', topics.CTAS['app'][0], theme='faq',
 cap_ml='ആൻഡ്രോയിഡിലും ഐഫോണിലും ആപ്പ് നൽകുന്നത തമ്മിലുള്ള വ്യത്യാസങ്ങൾ എന്തൊക്കെയാണ്? ആപ്പ് സ്റ്റോർ നിയമങ്ങളെക്കുറിച്ച് അറിയുക.',
 cap_en='What are the differences between publishing an app on Android and iPhone? Know about the App Store guidelines.',
 cap_mg='Android-ilum iPhone-ilum app kodukkunnathum thammilulla vyathyasangal enthellam? App store rules ariyoo.')
