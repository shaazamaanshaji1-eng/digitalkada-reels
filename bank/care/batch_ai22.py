# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd095', 'email_problem', 'A', 'shop', 'ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ?\nസാധാരണ മെയിൽ പോരാേ?', [('A', 'wide', 'സുരേഷേ, ജിമെയിൽ ഐഡി വെച്ച് ബിസിനസ് ചെയ്യുന്നത് കൊള്ളാമോ?'), ('V', 'V', 'ബിനൂ, ബിസിനസ് പേരിൽ തന്നെ ഇമെയിൽ ഉണ്ടാക്കുന്നതാണ് നല്ലത്.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രത്യേകത?'), ('V', 'wide', 'കസ്റ്റമേഴ്സിന് വിശ്വാസ്യത കൂടാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'നിങ്ങളുടെ ഡൊമെയ്ൻ പേര് തന്നെ ഇമെയിലിലും ഉപയോഗിക്കാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇത് ശരിയാക്കാം.')],
 'ബിസിനസ് വിശ്വാസ്യതക്ക്\nസ്വന്തം ഇമെയിൽ വേണം', topics.CTAS['care'][0], theme='new',
 cap_ml='വ്യക്തിഗത ഇമെയിലിന് പകരം ബിസിനസ് പേരിൽ മെയിൽ ഉപയോഗിക്കുന്നത് എങ്ങനെ സഹായിക്കും? ഇതേക്കുറിച്ച് കൂടുതൽ അറിയൂ.',
 cap_en='Why use a business email instead of a personal Gmail id? Boost your brand trust easily.',
 cap_mg='Personal email-nu pakaram business email upayogikkunnathu enthu kond nallathaanu?')

duo('dmd097', 'new_business', 'A', 'cafe', 'ഡൊമെയ്ൻ ഡെവലപ്പർ ഇന്റ പേരിൽ ആണോ?\nഇത് ഉടൻ നോക്കൂ!', [('A', 'wide', 'റോഷാ, ഞാൻ തന്നെയല്ലേ ഡൊമെയ്ൻ എടുത്തത്, പിന്നെ എന്താണ് പ്രശ്നം?'), ('V', 'V', 'ആൽവിനേ, പലപ്പോഴും ഡെവലപ്പർമാരുടെ പേരിൽ ആയിരിക്കും ഡൊമെയ്ൻ രജിസ്റ്റർ ചെയ്യുക.'), ('A', 'A', 'അതുകൊണ്ട് എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'wide', 'നാളെ അവരുമായി പ്രശ്നം ഉണ്ടായാൽ സൈറ്റ് കിട്ടാതെ വരാം.'), ('V', 'V', 'ഡൊമെയ്ൻ എപ്പോഴും നിങ്ങളുടെ സ്വന്തം അക്കൗണ്ടിൽ തന്നെ ആയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അത് പരിശോധിക്കാം.')],
 'ഡൊമെയ്ൻ സ്വന്തം പേരിൽ\nമാത്രം രജിസ്റ്റർ ചെയ്യുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ നിങ്ങളുടെ സ്വന്തം പേരിലാണോ രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത്? മറ്റൊരാളുടെ പേരിലായാൽ എന്തൊക്കെ പ്രശ്നങ്ങൾ വരാം?',
 cap_en='Is your domain registered in your own name? Check it before it causes trouble.',
 cap_mg='Domain ningalude swantham peril thanneyaano? Ippol thanne check cheyyuka.')

duo('dmd098', 'old_website', 'A', 'teashop', 'വെബ്സൈറ്റ് മെയിന്റനൻസ് എന്തിനാണ്?\nപണം കളയുന്നത് വെറുതെയോ?', [('A', 'wide', 'വിഷ്ണൂ, സൈറ്റ് ഉണ്ടാക്കി കഴിഞ്ഞാൽ പിന്നെ എന്തിനാണ് മെയിന്റനൻസ്?'), ('V', 'V', 'അനൂ, കാലഘട്ടത്തിനനുസരിച്ച് അപ്ഡേറ്റുകൾ ചെയ്യേണ്ടതുണ്ട്.'), ('A', 'A', 'അത് ചെയ്തില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'സൈറ്റ് പതുക്കെയാവാനും ഹാക്ക് ചെയ്യപ്പെടാനും സാധ്യതയുണ്ട്.'), ('V', 'V', 'സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് വളരെ അത്യാവശ്യമാണ്.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ ഇത് മുടക്കാതെ ചെയ്യാം.')],
 'കൃത്യമായ മെയിന്റനൻസ്\nസൈറ്റിന്റെ സുരക്ഷയാണ്', topics.CTAS['care'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് മെയിന്റനൻസ് കൃത്യമായി ചെയ്യേണ്ടത് എന്തിനാണ്? അറിഞ്ഞിരിക്കേണ്ട പ്രധാന വിവരങ്ങൾ.',
 cap_en='Why is website maintenance important for your business? Keep your site safe and fast.',
 cap_mg='Website maintenance krithyamayi cheyyandathu enthu kondanu? Ithu sradhikkuka.')

duo('dmd099', 'new_business', 'A', 'classroom', 'ഡൊമെയ്നും ഹോസ്റ്റിംഗും ഒന്നാണോ?\nപലർക്കും അറിയാത്ത സത്യം!', [('A', 'wide', 'ആദർശേ, സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ ഡൊമെയ്ൻ മാത്രം എടുത്താൽ പോരെ?'), ('V', 'V', 'നിമ്മീ, പോരാ, വിവരങ്ങൾ സൂക്ഷിക്കാൻ ഹോസ്റ്റിംഗ് കൂടിയേ തീരൂ.'), ('A', 'A', 'ഇവ രണ്ടും ഇല്ലാതെ സൈറ്റ് പ്രവർത്തിക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല, രണ്ടും ഒന്നിനൊന്ന് ആശ്രയിച്ചാണ് ഇരിക്കുന്നത്.'), ('V', 'V', 'ഇതേക്കുറിച്ച് അറിയാതെ പലർക്കും പണം നഷ്ടപ്പെടാറുണ്ട്.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'ഡൊമെയ്നും ഹോസ്റ്റിംഗും\nഒരുപോലെ പ്രധാനമാണ്', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്നും ഹോസ്റ്റിംഗും ഒന്നാണോ? ബിസിനസ് വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട അടിസ്ഥാന കാര്യങ്ങൾ.',
 cap_en='Are domain and hosting the same thing? Basic facts every business owner should know.',
 cap_mg='Domain-um hosting-um onnanaano? Aadyamayi ariyendi vanna karyangal.')

