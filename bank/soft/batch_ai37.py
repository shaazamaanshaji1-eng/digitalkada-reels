# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd174', 'agency', 'B', 'cafe', 'ഡൊമെയ്ൻ പേര് മറ്റൊരാളുടെ\nഇമെയിലിൽ വാങ്ങിയാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റ് ഉണ്ടാക്കാൻ കൊടുത്തപ്പോൾ ഡൊമെയ്ൻ അവർ അവരുടെ മെയിലിൽ എടുത്തു.'), ('V', 'V', 'ആൽവിനേ, അത് വലിയ അബദ്ധമാണ്. ഡൊമെയ്ൻ എപ്പോഴും നിങ്ങളുടെ സ്വന്തം മെയിൽ ഐഡിയിൽ വേണം.'), ('A', 'A', 'അവർ എടുത്താൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'നാളെ ആ ബന്ധം മോശമായാൽ വെബ്സൈറ്റിന്റെ നിയന്ത്രണം നിങ്ങളുടെ കയ്യിൽ ഉണ്ടാകില്ല.'), ('V', 'V', 'പുതുക്കാൻ വൈകിയാലോ മറ്റോ നിങ്ങളുടെ വെബ്സൈറ്റ് തന്നെ നഷ്ടപ്പെട്ടേക്കാം.'), ('A', 'wide', 'ശരിയാണ്, ഉടനെ തന്നെ അത് എന്റെ പേരിലേക്ക് മാറ്റാൻ പറയാം.')],
 'ഡൊമെയ്ൻ നിയന്ത്രണം\nനിങ്ങളുടെ കയ്യിലാവട്ടെ', topics.CTAS['soft'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മിക്കുമ്പോൾ ഡൊമെയ്ൻ പേര് നിങ്ങളുടെ സ്വന്തം ഇമെയിൽ ഐഡിയിൽ തന്നെ വാങ്ങാൻ ശ്രദ്ധിക്കണം. ഇത് പിന്നീട് ഉണ്ടായേക്കാവുന്ന വലിയ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും. ഈ കാര്യം ശ്രദ്ധിച്ചോ?',
 cap_en='Always ensure your domain name is registered under your own email address. This prevents losing control over your website in the future. Did you check this for your site?',
 cap_mg='Website domain swantham mail ID-yil thanne vanguka. Control eppozhum nimmude kayyil irikkan ithu mukhyamanu. Ee karyam onnu check cheytho?')

duo('swd175', 'service_business', 'A', 'hotellobby', 'സ്റ്റാഫ് മാറിയാലും ബിസിനസ് ഡാറ്റ\nനഷ്ടപ്പെടാതെ ഇരിക്കാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ജെയ്സൺ, പഴയ സ്റ്റാഫ് പോയപ്പോൾ കുറേ കസ്റ്റമർ ഡീറ്റെയിൽസ് കാണാനില്ല.'), ('V', 'V', 'നീതൂ, അതിനാണ് ഓരോ സ്റ്റാഫിനും സെപ്പറേറ്റ് ലോഗിൻ ഉള്ള ഒരു സോഫ്റ്റ്വെയർ വേണ്ടത്.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'അവർക്ക് കാണാൻ പറ്റുന്ന കാര്യങ്ങൾ നിങ്ങൾക്ക് ലിമിറ്റ് ചെയ്യാം, ഡാറ്റ ഡിലീറ്റ് ചെയ്യാനും പറ്റില്ല.'), ('V', 'V', 'ആര് എന്ത് മാറ്റം വരുത്തി എന്ന് കൃത്യമായി ട്രാക്ക് ചെയ്യാനും സാധിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാ ഡാറ്റയും ഒരു സിസ്റ്റത്തിലേക്ക് മാറ്റണം.')],
 'ഡാറ്റ സുരക്ഷിതം\nബിസിനസ് ഭദ്രം', topics.CTAS['soft'][0], theme='faq',
 cap_ml='സ്ഥാപനത്തിലെ സ്റ്റാഫ് മാറിയാലും നിങ്ങളുടെ ബിസിനസ് ഡാറ്റ നഷ്ടപ്പെടാതിരിക്കാൻ ഒരു കേന്ദ്രീകൃത സിസ്റ്റം അത്യാവശ്യമാണ്. ഡാറ്റ സുരക്ഷിതമായി സൂക്ഷിക്കാൻ നിങ്ങൾ എന്താണ് ചെയ്യുന്നത്? ഷെയർ ചെയ്യൂ.',
 cap_en='A centralized system is essential to prevent data loss when staff leave your business. How are you keeping your business data secure? Share with us.',
 cap_mg='Staff maariyalum business data nashtapedaathirikkan oru system venam. Data secure aakkan ningal enthu cheyyunnu? Share cheyyu.')

duo('swd176', 'institute', 'A', 'classroom', 'വെബ് ആപ്പുകൾക്കായി ചിലവാകുന്ന തുക\nഎന്തിനെയൊക്കെ ആശ്രയിച്ചിരിക്കും?', [('A', 'wide', 'ആദർശേ, ഒരു സോഫ്റ്റ്വെയർ ചെയ്യാൻ ഓരോരുത്തരും ഓരോ തുകയാണല്ലോ പറയുന്നത്?'), ('V', 'V', 'നിമ്മീ, അത് അതിലുള്ള ഫീച്ചറുകളെയും സ്ക്രീനുകളുടെ എണ്ണത്തെയും ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'വേറെ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ്, സെക്യൂരിറ്റി എന്നിവ ഇതിൽ പ്രധാനമാണ്.'), ('V', 'V', 'നിങ്ങളുടെ ബിസിനസ്സിന് എത്രത്തോളം സങ്കീർണ്ണമായ റിപ്പോർട്ടുകൾ വേണം എന്നതും പ്രധാനമാണ്.'), ('A', 'wide', 'അപ്പോൾ വേണ്ട കാര്യങ്ങൾ മുൻകൂട്ടി പ്ലാൻ ചെയ്താൽ പണി എളുപ്പമാകും.')],
 'ഫീച്ചറുകൾ തീരുമാനിക്കും\nനിങ്ങളുടെ ബജറ്റ്', topics.CTAS['soft'][0], theme='new',
 cap_ml='ഒരു വെബ് ആപ്പ് അല്ലെങ്കിൽ സോഫ്റ്റ്വെയർ നിർമ്മിക്കുമ്പോൾ അതിന്റെ ചിലവ് തീരുമാനിക്കുന്ന ഘടകങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? പ്ലാനിംഗ് ആണ് ഏറ്റവും പ്രധാനം. ഈ വീഡിയോ കണ്ട് മനസ്സിലാക്കൂ.',
 cap_en='Do you know what factors determine the cost of building a web app or software? Planning is key. Watch this video to learn more.',
 cap_mg='Software nirmikkan ulla chilavu enthine okke asrayichirikkum? Features-um screens-um anusarichu ithil mattam varum. Ithu onnu kandu nokku.')
