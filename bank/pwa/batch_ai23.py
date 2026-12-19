# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd088', 'small_shop', 'A', 'shop', 'വെബ്സൈറ്റും ആപ്പും തമ്മിലുള്ള\nയഥാർത്ഥ വ്യത്യാസം എന്ത്?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയ്ക്ക് വെബ്സൈറ്റ് മതിയോ അതോ ആപ്പ് വേണോ?'), ('V', 'V', 'ബിനൂ, രണ്ടും കൂടി ചേർന്ന പ്രോഗ്രസീവ് വെബ് ആപ്പ് അഥവാ പിഡബ്ല്യുഎ നോക്കൂ.'), ('A', 'A', 'അത് വെബ്സൈറ്റ് തന്നെയല്ലേ? വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ഇത് ബ്രൗസറിൽ നിന്ന് തന്നെ ആപ്പ് പോലെ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'ഹോം സ്ക്രീനിൽ ഐക്കൺ വരും, പ്ലേ സ്റ്റോറിൽ പോകേണ്ട കാര്യവുമില്ല.'), ('A', 'wide', 'അപ്പോൾ വെബ്സൈറ്റിന്റെ ഗുണവും ആപ്പിന്റെ സൗകര്യവും കിട്ടുമല്ലേ?')],
 'വെബ്സൈറ്റും ആപ്പും\nഒന്നായി മാറുന്നു', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='കേരളത്തിലെ ചെറുകിട ബിസിനസുകാർക്ക് വെബ്സൈറ്റ് വേണോ ആപ്പ് വേണോ എന്ന കൺഫ്യൂഷൻ ഉണ്ടോ? പിഡബ്ല്യുഎ എന്ന സാങ്കേതികവിദ്യ ഉപയോഗിച്ച് നിങ്ങൾക്ക് രണ്ടിന്റെയും ഗുണം ഒരുമിച്ച് നേടാം. പ്ലേ സ്റ്റോർ സഹായമില്ലാതെ തന്നെ ഉപഭോക്താക്കൾക്ക് ഇത് ഇൻസ്റ്റാൾ ചെയ്യാം. നിങ്ങളുടെ ബിസിനസ്സിന് ഇത് അനുയോജ്യമാണോ?',
 cap_en='Are you confused between a website and an app for your small shop in Kerala? PWA combines both features, allowing users to install it directly from the browser without Play Store. Is this the right choice for your business?',
 cap_mg='Website venamo app venamo ennu confusion undo? PWA upayogichal randinteyum gunam kittum. Play Store illathe thanne install cheyyam. Ningalkku ithu aavishyamundo?')
