# care: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd168', 'new_business', 'A', 'office', 'വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ?', [('A', 'wide', 'രാഹുലേ, നമ്മൾ പുതിയ വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ആദ്യം നോക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'അതിൽ ഒന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഡൊമെയ്ൻ എപ്പോഴും സ്വന്തം പേരിൽ ആയിരിക്കണം.'), ('V', 'V', 'കമ്പനിയുടെ ഇമെയിൽ ഐഡി ഉപയോഗിച്ച് വേണം അത് രജിസ്റ്റർ ചെയ്യാൻ.'), ('A', 'A', 'അത് ചെയ്താൽ എന്താണ് ഗുണം?'), ('V', 'wide', 'ഭാവിയിൽ വെബ്സൈറ്റിന്റെ നിയന്ത്രണം എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ തന്നെയുണ്ടാകും.'), ('A', 'wide', 'എന്നാൽ അത് ഉടൻ ശ്രദ്ധിക്കാം.')],
 'സ്വന്തം ഡൊമെയ്ൻ\nസുരക്ഷിത ബിസിനസ്', topics.CTAS['care'][0], theme='faq',
 cap_ml='പുതിയ വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ അറിയാം. ഡൊമെയ്ൻ ഉടമസ്ഥത എപ്പോഴും സ്വന്തം ബിസിനസ് ഇമെയിലിൽ സൂക്ഷിക്കുക. നിങ്ങളുടെ വെബ്സൈറ്റ് കാര്യങ്ങൾ കൃത്യമായി പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='Learn key things to check when building a business website in Kerala. Keep domain ownership under your business email. Have you verified your site details?',
 cap_mg='Pudhiya website cheyyumbol sradhikkenda kaaryangal ariyam. Domain udamasthatha eppozhum swantham business emaillil sookshikkuka. Ningalude website kaaryangal karthyamaayi parishodhichitto?')

duo('dmd170', 'email_problem', 'A', 'cafe', 'ബിസിനസ് ഇമെയിൽ ഉപയോഗിച്ചാൽ\nഎന്ത് ഗുണം?', [('A', 'wide', 'റോഷാ, സാധാരണ ഇമെയിൽ പോരേ, ബിസിനസ് ഇമെയിൽ എന്തിനാണ്?'), ('V', 'V', 'ആൽവിനേ, ബിസിനസ് ഇമെയിൽ നിങ്ങളുടെ ഡൊമെയ്ൻ നാമത്തിലാണ് വരുന്നത്.'), ('A', 'A', 'അതിന് എന്താണ് പ്രത്യേകത?'), ('V', 'wide', 'കസ്റ്റമേഴ്സിന് നിങ്ങളുടെ ബിസിനസിൽ കൂടുതൽ വിശ്വസ്തത തോന്നും.'), ('V', 'V', 'ഔദ്യോഗിക സന്ദേശങ്ങൾ അയക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'അത് വളരെ പ്രധാനപ്പെട്ട ഒരു കാര്യം തന്നെ.')],
 'ഔദ്യോഗിക ഇമെയിൽ\nവിശ്വാസ്യത കൂട്ടും', topics.CTAS['care'][0], theme='new',
 cap_ml='സാധാരണ ഇമെയിലിന് പകരം ബിസിനസ് ഇമെയിൽ ഉപയോഗിക്കുന്നത് വിശ്വാസ്യത വർദ്ധിപ്പിക്കും. സ്വന്തം ഡൊമെയ്ൻ നാമത്തിലുള്ള ഇമെയിൽ ഐഡി ബിസിനസിന് നൽകുന്ന് നേട്ടങ്ങൾ മനസ്സിലാക്കൂ. നിങ്ങൾ ബിസിനസ് ഇമെയിൽ ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='Using a business email instead of a personal one builds trust. Understand how domain-based emails help your business identity. Do you use a business email?',
 cap_mg='Sadharana emaillinu pakaram business email upayogikkunnath vishwasayatha vardhippikkum. Swantham domain naamathilulla email ID businessin nalkunna nettangal manassilaakko. Ningal business email upayogikkunundoo?')

duo('dmd171', 'old_website', 'B', 'home', 'വെബ്സൈറ്റ് വിവരങ്ങൾ\nനഷ്ടപ്പെടാതിരിക്കാൻ?', [('A', 'wide', 'അരുണേ, വെബ്സൈറ്റിന്റെ ബാക്ക്അപ്പ് പതിവായി എടുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, സൈറ്റിൽ മാറ്റങ്ങൾ വരുത്തുമ്പോൾ ബാക്ക്അപ്പ് അത്യാവശ്യമാണ്.'), ('A', 'A', 'ബാക്ക്അപ്പ് ഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'സാങ്കേതിക തരാറുകൾ വന്നാൽ വെബ്സൈറ്റ് വിവരങ്ങൾ നഷ്ടപ്പെടാം.'), ('V', 'V', 'കൃത്യമായ ബാക്ക്അപ്പ് ഉണ്ടെങ്കിൽ പെട്ടെന്ന് സൈറ്റ് പഴയപടിയാക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ ബാക്ക്അപ്പ് കൃത്യമായി സൂക്ഷിക്കും.')],
 'സുരക്ഷിത ബാക്ക്അപ്പ്\nസമാധാനമുള്ള ബിസിനസ്', topics.CTAS['care'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് വിവരങ്ങൾ സുരക്ഷിതമായിരിക്കാൻ പതിവായി ബാക്ക്അപ്പ് എടുക്കേണ്ടതുണ്ട്. സാങ്കേതിക തകരാറുകൾ ഉണ്ടായാൽ ഡാറ്റ നഷ്ടപ്പെടാതെ കാക്കാം. നിങ്ങളുടെ വെബ്സൈറ്റിന് ബാക്ക്അപ്പ് സംവിധാനമുണ്ടോ?',
 cap_en='Regular backups protect your website content from technical failures. Ensure quick recovery with updated site backups. Does your website have regular backups?',
 cap_mg='Website vivarangal surakshithamaayirikkaan pathivaayi backup edukkendathund. Saankethika thakaraarukal undayaal data nashtappedaathe kaakkaam. Ningalude websaitinu backup samvidhaanamundoo?')

duo('dmd172', 'nri_business', 'B', 'gulfoffice', 'ഡൊമെയ്ൻ കാലാവധി\nകഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ആസിഫേ, ഡൊമെയ്ൻ പുതുക്കൽ സമയം കഴിഞ്ഞാൽ വെബ്സൈറ്റ് നിലയ്ക്കുമോ?'), ('V', 'V', 'ഷഹാനേ, അതെ, പുതുക്കൽ തീയതി കഴിഞ്ഞാൽ വെബ്സൈറ്റ് പ്രവർത്തിക്കില്ല.'), ('A', 'A', 'പിന്നീട് അത് തിരികെ എടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'നിശ്ചിത സമയം കഴിഞ്ഞാൽ ആ ഡൊമെയ്ൻ നാമം മറ്റൊരാൾ സ്വന്തമാക്കിയേക്കാം.'), ('V', 'V', 'അതുകൊണ്ട് കൃത്യസമയത്ത് റിന്യൂവൽ തീയതി ഓർത്തുവെക്കണം.'), ('A', 'wide', 'ബിസിനസ് നടത്തുന്ന സുഹൃത്തിന് ഇത് ഉടൻ അയച്ചു കൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ കാലാവധി കഴിയുന്നതിന് മുൻപ് പുതുക്കിയില്ലെങ്കിൽ വെബ്സൈറ്റ് പ്രവർത്തനം നിലയ്ക്കും. നിങ്ങളുടെ ഡൊമെയ്ൻ പുതുക്കൽ തീയതി ഓർത്തു വെക്കുക. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='If you forget domain renewal, your website goes offline and someone else might register it. Always keep track of renewal dates. Share this video with a friend starting a business.',
 cap_mg='Domain kaalaavadhi kazhiyunnathinu munp pudhukkiyillel website pravarthanam nilaykkum. Ningalude domain pudhukkal theeyathi orthu mekkuka. Ee vivaram pudhiya business thudangunna suhruthinu ayachu kodukkoo.')

duo('dmd173', 'old_website', 'A', 'teashop', 'വെബ്സൈറ്റ് സമയാസമയം\nഅപ്ഡേറ്റ് ചെയ്യണമോ?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഉണ്ടാക്കിയ ശേഷം മെയിന്റനൻസ് ആവശ്യമുണ്ടോ?'), ('V', 'V', 'അനൂ, അതെ, സെക്യൂരിറ്റി അപ്ഡേറ്റുകളും കണ്ടന്റ് മാറ്റങ്ങളും ആവശ്യമാണ്.'), ('A', 'A', 'അത് ചെയ്യാതിരുന്നാൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'സൈറ്റിന്റെ വേഗത കുറയാനും സുരക്ഷാ പ്രശ്നങ്ങൾ വരാനും സാധ്യതയുണ്ട്.'), ('V', 'V', 'കൃത്യമായ പരിശോധന സൈറ്റിന്റെ പ്രവർത്തനം മെച്ചപ്പെടുത്തും.'), ('A', 'wide', 'കാര്യങ്ങൾ വ്യക്തമായി, ഇനി കൃത്യമായി ശ്രദ്ധിക്കാം.')],
 'കൃത്യമായ അപ്ഡേറ്റ്\nമികച്ച വെബ്സൈറ്റ്', topics.CTAS['care'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് സുരക്ഷിതമായി പ്രവർത്തിക്കാൻ കൃത്യമായ മെയിന്റനൻസ് ആവശ്യമാണ്. ചെറിയ മാറ്റങ്ങളും സെക്യൂരിറ്റി അപ്ഡേറ്റുകളും സൈറ്റിന്റെ വേഗത നിലനിർത്തും. നിങ്ങളുടെ വെബ്സൈറ്റ് അപ്ഡേറ്റ് ചെയ്യാറുണ്ടോ?',
 cap_en='Regular website maintenance ensures security and optimal speed. Keep your site updated with technical checks. Do you maintain your business site regularly?',
 cap_mg='Website surakshithamaayi pravarthikkaan karthyamaaya maintenance aavashyamahnu. Cheriya maattangalum security updatukalum sitinte vegatha nilanirthum. Ningalude website update cheyyaarundoo?')

