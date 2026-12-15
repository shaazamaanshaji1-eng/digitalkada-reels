# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd056', 'email_problem', 'B', 'shop', 'പേഴ്സണൽ ഇമെയിൽ ഉപയോഗിച്ച്\nബിസിനസ് ചെയ്യുന്നത് ശരിയാണോ?', [('A', 'wide', 'സുരേഷേ, ഞാൻ ബിസിനസ് ആവശ്യങ്ങൾക്ക് ജിമെയിൽ തന്നെയാണ് ഉപയോഗിക്കുന്നത്.'), ('V', 'V', 'ബിനൂ, അതിനേക്കാൾ വിശ്വാസ്യത ബിസിനസ് ഇമെയിൽ ഉപയോഗിക്കുമ്പോഴാണ് ലഭിക്കുക.'), ('A', 'A', 'ബിസിനസ് ഇമെയിൽ എന്ന് പറയുമ്പോൾ എന്താണ് വ്യത്യാസം?'), ('V', 'wide', 'നിങ്ങളുടെ വെബ്സൈറ്റ് പേരിന് ഒപ്പമുള്ള ഇമെയിൽ ഐഡി ആണത്.'), ('V', 'V', 'ഇത് കസ്റ്റമേഴ്സിന് നിങ്ങളുടെ ബ്രാൻഡിലുള്ള വിശ്വാസം വർദ്ധിപ്പിക്കും.'), ('A', 'wide', 'ശരിയാണ്, പ്രൊഫഷണൽ ലുക്ക് കിട്ടാൻ അത് വേണം.')],
 'ബ്രാൻഡ് പേരിൽ ഇമെയിൽ\nവിശ്വാസ്യത വർദ്ധിപ്പിക്കും', topics.CTAS['care'][0], theme='new',
 cap_ml='കേരളത്തിലെ ബിസിനസ്സുകൾക്ക് പ്രൊഫഷണൽ ഇമെയിൽ ഐഡി ആവശ്യമാണോ? നിങ്ങളുടെ ബ്രാൻഡ് പേര് ഇമെയിലിൽ ഉണ്ടെങ്കിൽ വിശ്വാസ്യത കൂടും. ഇതിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Why use a business email instead of a personal one? It builds trust and professionalism for your brand. Need help setting it up?',
 cap_mg='Business email enthinu? Personal email-nekkal nallath branded email id aanu. Ningalude brand name-il email undo?')

duo('dmd058', 'new_business', 'A', 'home', 'ഡൊമെയ്ൻ ഡെവലപ്പർ\nപേരിലാണോ എടുത്തത്?', [('A', 'wide', 'അരുണേ, എന്റെ വെബ്സൈറ്റ് ഡൊമെയ്ൻ എന്റെ പേരിലാണോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'സ്നേഹേ, പലപ്പോഴും ഡെവലപ്പർമാരുടെ ഇമെയിലിലാകും ഇത് രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടാവുക.'), ('A', 'A', 'അതുകൊണ്ട് എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'wide', 'ഭാവിയിൽ ഡെവലപ്പറെ മാറ്റേണ്ടി വന്നാൽ ഡൊമെയ്ൻ കൈമാറാൻ ബുദ്ധിമുട്ട് വരും.'), ('V', 'V', 'ഡൊമെയ്ൻ ഓണർഷിപ്പ് എപ്പോഴും ബിസിനസ് ഉടമയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ഉടനെ തന്നെ അത് ചെക്ക് ചെയ്യണം.')],
 'ഡൊമെയ്ൻ ഉടമസ്ഥാവകാശം\nസ്വന്തം പേരിൽ ഉറപ്പാക്കൂ', topics.CTAS['care'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് ഡൊമെയ്ൻ നിങ്ങളുടെ സ്വന്തം പേരിലാണോ? ഡെവലപ്പർമാരുടെ പേരിൽ ആയാൽ ഉള്ള ദോഷങ്ങൾ അറിയുക. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en="Is your domain registered in your name or your developer's? Ownership is key for your business security. Check it now.",
 cap_mg='Domain developer-inte peril aano? Ownership ningalude peril aanenn urappu varuthuka. Ithinekkurichu kooduthal ariyaamo?')

duo('dmd060', 'old_website', 'B', 'teashop', 'വെബ്സൈറ്റ് മെയിന്റനൻസ്\nഎന്തിനാണ് ചെയ്യുന്നത്?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഉണ്ടാക്കി കഴിഞ്ഞാൽ പിന്നെ എന്തിനാണ് മെയിന്റനൻസ്?'), ('V', 'V', 'അനൂ, സൈറ്റ് സുരക്ഷിതമായിരിക്കാനും വേഗത നിലനിർത്താനും ഇത് ആവശ്യമാണ്.'), ('A', 'A', 'ഇതൊരു അധിക ചിലവല്ലേ?'), ('V', 'wide', 'അല്ല, കൃത്യമായ അപ്\u200cഡേറ്റുകൾ ചെയ്തില്ലെങ്കിൽ സൈറ്റ് ഹാക്ക് ചെയ്യപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ചെറിയ മാറ്റങ്ങളും പിശകുകളും തിരുത്താൻ മെയിന്റനൻസ് സഹായിക്കും.'), ('A', 'wide', 'അപ്പൊ വെബ്സൈറ്റ് വെറുതെ ഇട്ടാൽ പോരാ, നോക്കി നടത്തണം.')],
 'ഈ വിവരം പുതിയ\nസംരംഭകർക്ക് അയച്ചു നൽകൂ', topics.CTAS['care'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് മെയിന്റനൻസ് എന്തിന്? സൈറ്റിന്റെ സുരക്ഷയ്ക്കും വേഗതയ്ക്കും ഇത് അത്യാവശ്യമാണ്. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why do you need website maintenance? It keeps your site secure and fast. Send this to a friend starting a business.',
 cap_mg='Website maintenance enthinu? Site safe aayi irikkan ithu venam. Puthiya business thudangiyavarkku ithu ayachu kodukku.')

