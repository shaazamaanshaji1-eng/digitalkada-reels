# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd274', 'handmade_seller', 'B', 'teashop', 'ബിസിനസ് വെബ്സൈറ്റ് തുടങ്ങാൻ\nഉദ്ദേശിക്കുന്ന സഹോദരന് ഷെയർ ചെയ്യൂ', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈൻ വിൽപന തുടങ്ങാൻ ഉദ്ദേശിക്കുന്ന അനിയന് എന്താണ് ഉപദേശിക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, ആദ്യം ആവശ്യമായ പ്രോഡക്റ്റ് ഫോട്ടോകളും വിവരങ്ങളും തയ്യാറാക്കാൻ പറയൂ.'), ('A', 'A', 'വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'സ്വന്തമായി ഓർഡറുകൾ മാനേജ് ചെയ്യാൻ കഴിയുന്ന സിസ്റ്റം തിരഞ്ഞെടുക്കാൻ പറയണം.'), ('V', 'V', 'ഡൊമൈനും പേയ്മെന്റ് അക്കൗണ്ടുകളും സ്വന്തം പേരിൽ തന്നെ എടുക്കാൻ ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇപ്പോൾ തന്നെ അനിയന് ഷെയർ ചെയ്തു കൊടുക്കാം!')],
 'പുതിയ കട തുടങ്ങുന്ന\nസഹോദരന് ഷെയർ ചെയ്യൂ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങാൻ നിൽക്കുന്ന സുഹൃത്തുക്കൾ ഉണ്ടോ? അവർക്ക് പേയ്മെന്റും വെബ്സൈറ്റ് ഡൊമൈനും സ്വന്തം പേരിൽ എടുക്കാൻ ഓർമ്മിപ്പിക്കൂ. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to launch an online business? Make sure to own your domain name and payment accounts. Share this video with a friend starting a new store.',
 cap_mg='Puthiya business thudangunna friend-nu ee video ayachu kodukkoo. Domain-um payment account-um swantham peril edukkaam.')

