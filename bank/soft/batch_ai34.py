# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd165', 'service_business', 'A', 'cafe', 'വെബ്സൈറ്റ് ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വേണോ?', [('A', 'wide', 'റോഷാ, ആപ്പ് പണിയുമ്പോൾ ഡൊമെയ്ൻ ആരുടെ പേരിൽ വാങ്ങണം?'), ('V', 'V', 'ആൽവിനേ, ഡൊമെയ്നും അഡ്മിൻ ആക്സസും എപ്പോഴും ബിസിനസ്സ് ഉടമയുടെ പേരിൽ വേണം.'), ('A', 'A', 'ഡെവലപ്പർ അവരുടെ ഇമെയിലിൽ എടുത്താൽ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'പിന്നീട് അക്കൗണ്ട് മാറ്റാനോ നിയന്ത്രണം കിട്ടാനോ പ്രയാസം നേരിടും.'), ('V', 'V', 'നിങ്ങളുടെ സ്വന്തം ഐഡി ഉപയോഗിച്ച് സർവീസുകൾ വാങ്ങുന്നതാണ് സുരക്ഷിതം.'), ('A', 'wide', 'ഇന്നുതന്നെ എൻ്റെ ഇമെയിൽ ഐഡി നൽകി വാങ്ങാം.')],
 'ഡൊമെയ്ൻ ആക്സസ് എപ്പോഴും\nസ്വന്തം പേരിൽ വെക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റും ആപ്പും ചെയ്യുമ്പോൾ ഡൊമെയ്ൻ അഡ്മിൻ ആക്സസ് സ്വന്തം ഇമെയിൽ ഐഡിയിൽ തന്നെ വാങ്ങുക. ഡെവലപ്പർമാരുടെ അക്കൗണ്ടിൽ വാങ്ങുന്നത് പിന്നീട് പ്രശ്നങ്ങൾ ഉണ്ടാക്കാം. നിങ്ങളുടെ വെബ്സൈറ്റ് ഡൊമെയ്ൻ ആരുടെ പേരിലാണ്?',
 cap_en='Always buy your website domain and admin accounts using your own primary business email address. Never leave domain ownership under third-party emails. Who owns your business domain name?',
 cap_mg='Website-um app-um cheyyumbol domain admin access sontham email ID-yil thanne vaanguka. Developer-maarude accountil vaangunnath prashnam undaakkaam. Ningalude website domain aarde perilaanu?')
