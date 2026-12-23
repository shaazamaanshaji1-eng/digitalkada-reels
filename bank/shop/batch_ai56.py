# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd244', 'spices_export', 'B', 'office', 'ഓൺലൈൻ ഓർഡറുകൾ അയക്കാൻ\nഡെലിവറി പ്ലാൻ എങ്ങനെ ഉണ്ടാക്കാം?', [('A', 'wide', 'രാഹുലേ, സുഗന്ധവ്യഞ്ജനങ്ങൾ ഓൺലൈനായി വിൽക്കുമ്പോൾ ഡെലിവറി എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'V', 'നേഹേ, ഡെലിവറി പങ്കാളികളെ തിരഞ്ഞെടുത്ത് കൃത്യമായ ഷിപ്പിങ് പ്ലാൻ ആദ്യം ഉണ്ടാക്കണം.'), ('A', 'A', 'റിട്ടേൺ വരികയാണെങ്കിൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'വ്യക്തമായ റിട്ടേൺ പോളിസിയും ഓർഡർ നോട്ടിഫിക്കേഷനും വെബ്സൈറ്റിൽ നൽകണം.'), ('V', 'V', 'കസ്റ്റമർക്ക് ട്രാക്കിങ് വിവരങ്ങൾ കൃത്യമായി മെസ്സേജ് വഴി അയച്ചു കൊടുക്കണം.'), ('A', 'wide', 'എന്നാൽ ആളുകൾക്ക് വിശ്വസിച്ച് ഓർഡർ ചെയ്യാം.')],
 'കൃത്യമായ ഷിപ്പിങ് പ്ലാൻ\nകസ്റ്റമർ വിശ്വാസം കൂട്ടും', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ സ്റ്റോറുകളിൽ മികച്ച ഡെലിവറി പ്ലാനും റിട്ടേൺ പോളിസിയും വളരെ പ്രധാനമാണ്. കസ്റ്റമർക്ക് ട്രാക്കിങ് സന്ദേശങ്ങൾ അയക്കുന്നത് വിശ്വാസ്യത കൂട്ടും. ഡെലിവറി ക്രമീകരണങ്ങളെക്കുറിച്ച് അറിയണോ?',
 cap_en='A clear shipping plan and return policy are crucial for online stores. Sending tracking updates builds customer trust. Need help with delivery integration?',
 cap_mg='Online store-ukalil mikacha delivery plan-um return policy-um valare pradhaanamaanu. Customer-kk tracking messages ayakkunnathu vishwaasayatha kootum. Enthanu ningaluda doubt?')

duo('spd246', 'nri_seller', 'A', 'gulfoffice', 'ഡൊമൈൻ ഐ.ഡി നിങ്ങളുടെ\nപേരിൽ തന്നെ വേണമെന്നുണ്ടോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിൽ പുതിയ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ വെബ്സൈറ്റ് ചെയ്യുകയാണ്.'), ('V', 'V', 'ഷഹാനേ, വെബ്സൈറ്റ് ഡൊമൈൻ നിങ്ങളുടെ സ്വന്തം ഈമെയിൽ ഐ.ഡിയിൽ വാങ്ങാൻ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'മറ്റുള്ളവരുടെ പേരിൽ വാങ്ങിയാൽ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'ബിസിനസിന്റെ നിയന്ത്രണവും അഡ്മിൻ ആക്സസ്സും എപ്പോഴും ഉടമയുടെ കയ്യിൽ തന്നെ വേണം.'), ('V', 'V', 'പിന്നീട് സൈറ്റിൽ മാറ്റങ്ങൾ വരുത്താനും ഡൊമൈൻ പുതുക്കാനും അത് അത്യാവശ്യമാണ്.'), ('A', 'wide', 'എന്നാൽ എന്റെ സ്വന്തം ഈമെയിൽ തന്നെ നൽകാം.')],
 'ഡൊമൈൻ ഉടമസ്ഥത എപ്പോഴും\nനിങ്ങളുടെ പേരിൽ തന്നെ വെക്കുക', topics.CTAS['shop'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മിക്കുമ്പോൾ ഡൊമൈൻ പേരും അഡ്മിൻ ആക്സസ്സും നിങ്ങളുടെ സ്വന്തം ഈമെയിൽ ഐ.ഡിയിൽ തന്നെ വാങ്ങുക. ബിസിനസ്സ് ഉടമയ്ക്ക് തന്നെയായിരിക്കണം പൂർണ്ണ നിയന്ത്രണം. ഇതിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Always ensure your website domain and admin access are registered under your own email ID. The business owner must hold full control. Got questions about domains?',
 cap_mg='Website nirmikkumbol domain perum admin access-um ningalude swantham email ID-yil thanne vaanguka. Business udamaykku thanneyaayirikkanam poornna niyanthranam. Choykkoo?')

duo('spd248', 'home_baker', 'B', 'home', 'മാർക്കറ്റ്പ്ലേസോ സ്വന്തം വെബ്സൈറ്റോ\nബിസിനസിന് മികച്ചത്?', [('A', 'wide', 'അരുണേ, ഉൽപ്പന്നങ്ങൾ വിൽക്കാൻ സ്വന്തം വെബ്സൈറ്റാണോ മാർക്കറ്റ്പ്ലേസ് ആണോ നല്ലത്?'), ('V', 'V', 'സ്നേഹേ, സ്വന്തം സൈറ്റ് ആകുമ്പോൾ കസ്റ്റമർ വിവരങ്ങളും ബ്രാൻഡ് നിയന്ത്രണവും നിങ്ങളുടേതാണ്.'), ('A', 'A', 'മാർക്കറ്റ്പ്ലേസുകളിൽ വിൽക്കുമ്പോഴുള്ള വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'അവിടെ കസ്റ്റമർ ട്രാഫിക് കിട്ടുമെങ്കിലും അവരുടെ നിബന്ധനകൾ പാലിക്കേണ്ടി വരും.'), ('V', 'V', 'ദിവസവും ഓർഡറുകൾ ആര് മാനേജ് ചെയ്യും എന്നതിനെ ആശ്രയിച്ചാണ് തീരുമാനം.'), ('A', 'wide', 'എന്റെ ആവശ്യത്തിനനുസരിച്ച് ഞാൻ തീരുമാനിക്കാം.')],
 'ബിസിനസ് ലക്ഷ്യം നോക്കി\nവിൽപന മാർഗ്ഗം തിരഞ്ഞെടുക്കാം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റും മാർക്കറ്റ്പ്ലേസുകളും തമ്മിൽ വലിയ വ്യത്യാസങ്ങളുണ്ട്. കസ്റ്റമർ ഡാറ്റ സ്വന്തമായി വേണമെങ്കിൽ വെബ്സൈറ്റാണ് നല്ലത്. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം എന്ന് അറിയണോ?',
 cap_en='There is a big difference between having your own website and selling on marketplaces. Own websites give you customer data control. Want to know what suits your business best?',
 cap_mg='Swantham website-um marketplace-ukalum thammil valiya vyathyaasamundu. Customer data swanthamaayi venamengil website-aanu nallathu. Ningalude business-nu ethaanu nallathennu ariyano?')

