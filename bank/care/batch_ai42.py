# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd188', 'old_website', 'A', 'cafe', 'വെബ്സൈറ്റ് ബാക്കപ്പ് \nഉണ്ടോ എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'റോഷാ, എന്റെ വെബ്സൈറ്റിലെ ഡാറ്റ ഒക്കെ സേഫ് ആണോ എന്ന് എങ്ങനെ ഉറപ്പിക്കാം?'), ('V', 'V', 'ആൽവിനേ, ഹോസ്റ്റിംഗ് പാനൽ വഴി ബാക്കപ്പ് എടുക്കുന്നുണ്ടോ എന്ന് ആദ്യം പരിശോധിക്കണം.'), ('A', 'A', 'ഡെവലപ്പർ അത് ചെയ്തു തന്നിട്ടുണ്ടാകില്ലേ?'), ('V', 'wide', 'സാധാരണയായി ഉണ്ടാകും, എങ്കിലും ബാക്കപ്പ് ഫയലുകൾ നിങ്ങളുടെ കയ്യിൽ കൂടി ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'സൈറ്റ് ഹാക്ക് ചെയ്യപ്പെടുകയോ സെർവർ കംപ്ലൈന്റ് ആകുകയോ ചെയ്താൽ ഇത് ഉപകരിക്കും.'), ('A', 'wide', 'അതൊരു നല്ല പോയിന്റ് ആണ്, ഉടൻ തന്നെ ബാക്കപ്പ് ഫയലുകൾ ചോദിച്ചു വാങ്ങണം.')],
 'ബാക്കപ്പ് ഫയലുകൾ \nകയ്യിൽ കരുതുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് ഡാറ്റ സുരക്ഷിതമാണോ? ബാക്കപ്പ് ഫയലുകളുടെ പ്രാധാന്യത്തെക്കുറിച്ചും അത് എങ്ങനെ പരിശോധിക്കണമെന്നും അറിയുക. സഹായത്തിന് കമന്റ് ചെയ്യൂ.',
 cap_en='Is your website data safe? Learn how to verify your website backups and protect your business information. Comment for details.',
 cap_mg='Website backup undo ennu engane ariyam? Data nashappedathirikkan backup files kayyil karuthuka. Kooduthal ariyan comment cheyyu.')

duo('dmd189', 'new_business', 'B', 'classroom', 'ഡൊമെയ്ൻ ഡെവലപ്പർ \nപേരിലാണോ? ഉടൻ നോക്കൂ', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ ഡൊമെയ്ൻ ആരുടെ പേരിലാണ് വാങ്ങേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, എപ്പോഴും ബിസിനസ് ഉടമയുടെ പേരിലും ഇമെയിൽ ഐഡിയിലും തന്നെ വാങ്ങണം.'), ('A', 'A', 'ഡെവലപ്പർ അവരുടെ അക്കൗണ്ടിൽ വാങ്ങി തരാം എന്ന് പറഞ്ഞല്ലോ?'), ('V', 'wide', 'അങ്ങനെ ചെയ്താൽ പിന്നീട് ഡൊമെയ്നിന്റെ പൂർണ്ണ നിയന്ത്രണം നിങ്ങൾക്ക് കിട്ടാൻ പ്രയാസമാകും.'), ('V', 'V', 'ഫുൾ ആക്സസ് നിങ്ങളുടെ കയ്യിൽ തന്നെ ഉണ്ടെന്ന് തുടക്കത്തിലേ ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഭാഗ്യം, ഇത് നേരത്തെ അറിഞ്ഞത് നന്നായി, ഞാൻ തന്നെ അത് വാങ്ങാം.')],
 'ഡൊമെയ്ൻ ഉടമസ്ഥാവകാശം \nനിങ്ങൾക്ക് തന്നെ', topics.CTAS['care'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് ഡൊമെയ്ൻ നിങ്ങളുടെ സ്വന്തം പേരിലാണോ? ഭാവിയിൽ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ ഇത് ശ്രദ്ധിക്കുക. നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='Is your domain registered in your name? Ensure full ownership of your business website from day one. Share your thoughts below.',
 cap_mg='Domain developer-inte peril aano? Full control ningalude peril thanne urappakkuka. Ningalku ee anubhavam undayo?')

duo('dmd190', 'old_website', 'B', 'teashop', 'വെബ്സൈറ്റ് മെയിന്റനൻസ് \nഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'വിഷ്ണൂ, ഒരിക്കൽ സൈറ്റ് ഉണ്ടാക്കിയാൽ പിന്നെ അതിൽ മാറ്റങ്ങൾ വരുത്തേണ്ട കാര്യമുണ്ടോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, സൈറ്റിലെ പ്ലഗിന്നുകളും സെക്യൂരിറ്റിയും കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ കുഴപ്പമുണ്ടോ?'), ('V', 'wide', 'സൈറ്റ് സ്ലോ ആകാനും ഹാക്ക് ചെയ്യപ്പെടാനും സാധ്യത കൂടുതലാണ്.'), ('V', 'V', 'ചെറിയ മാറ്റങ്ങൾ വരുത്താനും സുരക്ഷ ഉറപ്പാക്കാനും മെയിന്റനൻസ് അത്യാവശ്യമാണ്.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായി സൈറ്റ് ചെക്ക് ചെയ്യാൻ ഏൽപ്പിക്കണം.')],
 'ബിസിനസ് നടത്തുന്ന \nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['care'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റ് കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുന്നുണ്ടോ? സുരക്ഷയ്ക്കും വേഗതയ്ക്കും മെയിന്റനൻസ് അത്യാവശ്യമാണ്. ഈ വീഡിയോ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why is website maintenance important for your business? Avoid security risks and slow loading. Send this to a friend starting a shop.',
 cap_mg='Website maintenance enthinu? Security-kum speed-num ithu nallathaanu. Send this to a friend starting a shop.')

