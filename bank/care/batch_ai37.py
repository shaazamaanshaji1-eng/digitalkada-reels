# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd159', 'email_problem', 'B', 'shop', 'ബിസിനസ് ഇമെയിൽ എന്തിന്?\nസാധാരണ മെയിൽ പോരേ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ കടയുടെ പേരിലുള്ള ഇമെയിൽ ഐഡി വേണമെന്ന് പറയുന്നത് എന്തിനാണ്? ജിമെയിൽ പോരേ?'), ('V', 'V', 'ബിനൂ, സാധാരണ മെയിൽ ഉപയോഗിക്കുന്നതിനേക്കാൾ വിശ്വാസ്യത ബിസിനസ് മെയിലിനാണ്.'), ('A', 'A', 'അത് എങ്ങനെയാണ്? രണ്ട് ഇമെയിലും ഒരേപോലെ തന്നെയല്ലേ പ്രവർത്തിക്കുന്നത്?'), ('V', 'wide', 'നിങ്ങളുടെ വെബ്സൈറ്റ് പേര് മെയിലിൽ വരുമ്പോൾ അത് ഒരു പ്രൊഫഷണൽ ഐഡന്റിറ്റി നൽകും.'), ('V', 'V', 'കൂടാതെ കമ്പനിയിൽ ഓരോ ഡിപ്പാർട്ട്മെന്റിനും പ്രത്യേക ഐഡികൾ നൽകാനും ഇത് ഉപകരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, കസ്റ്റമേഴ്സിന് ഒരു കോൺഫിഡൻസ് വരാൻ ഇത് സഹായിക്കും എന്ന് തോന്നുന്നു.')],
 'ബിസിനസ് വളരാൻ\nപ്രൊഫഷണൽ ഇമെയിൽ തുടങ്ങൂ', topics.CTAS['care'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് ഒരു പ്രൊഫഷണൽ ഇമെയിൽ ഐഡി ഉണ്ടോ? സാധാരണ ഇമെയിൽ മാറ്റി ബിസിനസ് ഇമെയിലിലേക്ക് മാറേണ്ടതിന്റെ ആവശ്യകത അറിയാം. കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ശ്രദ്ധിക്കുക.',
 cap_en='Why use a business email instead of a regular Gmail? Build trust and professionalism for your brand with a custom domain email.',
 cap_mg='Business email enthinu upayogikkanam? Ningalude brand trust koottaan ithu sahayikkum. Kooduthal ariyan video kaanuka.')

duo('dmd161', 'new_business', 'A', 'cafe', 'ഡൊമെയ്ൻ ഡെവലപ്പറുടെ പേരിലാണോ?\nഇത് ഉടൻ പരിശോധിക്കൂ', [('A', 'wide', 'റോഷാ, ഞാൻ പുതിയ ഷോപ്പിന് വേണ്ടി വെബ്സൈറ്റ് ചെയ്യാൻ കൊടുത്തു. ഡൊമെയ്ൻ ആരുടെ പേരിലായിരിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ഡൊമെയ്ൻ എപ്പോഴും ബിസിനസ് ഉടമയുടെ പേരിലും ഇമെയിലിലും തന്നെ ആയിരിക്കണം.'), ('A', 'A', 'ഡെവലപ്പർ അവരുടെ മെയിൽ ഐഡി വെച്ച് വാങ്ങിയാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'ഭാവിയിൽ ഡെവലപ്പറെ മാറ്റേണ്ടി വന്നാൽ ഡൊമെയ്ൻ ആക്സസ് കിട്ടാൻ വലിയ ബുദ്ധിമുട്ടാകും.'), ('V', 'V', 'നിങ്ങളുടെ ബ്രാൻഡ് പേരിന്റെ പൂർണ്ണ നിയന്ത്രണം എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ തന്നെ വേണം.'), ('A', 'wide', 'അത് ശരിയാണ്, പേര് നമ്മുടെ കയ്യിൽ തന്നെ ഇരിക്കുന്നതാണല്ലോ സുരക്ഷിതം.')],
 'ഡൊമെയ്ൻ ഉടമസ്ഥാവകാശം\nസ്വന്തം പേരിൽ ഉറപ്പാക്കൂ', topics.CTAS['care'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുന്നതിന് മുമ്പ് ഡൊമെയ്ൻ ആരുടെ പേരിലാണെന്ന് ഉറപ്പുവരുത്തുക. ബിസിനസ് ഉടമയുടെ ഇമെയിൽ ഐഡി തന്നെ ഇതിനായി ഉപയോഗിക്കണം. കൂടുതൽ വിവരങ്ങൾക്കായി വീഡിയോ കാണുക.',
 cap_en="Is your domain in the developer's name? Always ensure you own the rights to your business domain name. Avoid future access issues.",
 cap_mg='Domain developer-inte peril aano? Business owner-ude peril thanne domain vangaan sradhikkuka. Video share cheyyuka.')

duo('dmt164', 'old_website', 'B', 'classroom', '3 കാര്യം:\nവെബ്സൈറ്റ് പുതുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ആദർശേ, എന്റെ പഴയ വെബ്സൈറ്റ് ഒന്ന് പുതുക്കണം എന്ന് വിചാരിക്കുന്നു. എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ നോക്കണം. ഒന്ന്, സൈറ്റിന്റെ സ്പീഡ് മെച്ചപ്പെടുത്തുക.'), ('A', 'A', 'സ്പീഡ് കുറഞ്ഞാൽ കസ്റ്റമേഴ്സ് സൈറ്റ് വിട്ടു പോകുമല്ലേ? രണ്ടാമത്തെ കാര്യമോ?'), ('V', 'wide', 'രണ്ട്, ഇപ്പോൾ സൈറ്റ് മൊബൈലിൽ കാണാൻ നല്ല എളുപ്പമാണോ എന്ന് പരിശോധിക്കണം.'), ('V', 'V', 'മൂന്ന്, സൈറ്റിലെ സെക്യൂരിറ്റി സർട്ടിഫിക്കറ്റുകൾ എല്ലാം അപ്ഡേറ്റ് ആണെന്ന് ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ സൈറ്റ് കുറച്ചുകൂടി പ്രൊഫഷണൽ ആകുമെന്ന് ഉറപ്പാണ്.')],
 'കൃത്യമായ മെയിന്റനൻസ്\nവെബ്സൈറ്റിന് അത്യാവശ്യമാണ്', topics.CTAS['care'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് പഴയതാണോ? അത് പുതുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഈ വീഡിയോയിൽ. ബിസിനസ് വെബ്സൈറ്റുകൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യുക.',
 cap_en='3 tips for updating your business website. From speed to mobile responsiveness, make sure your site is up to date. Watch for more tips.',
 cap_mg='Website update cheyyumbol ee 3 karyangal sradhikkuka. Speed, mobile view, pinne security. Ningalude website ippol thanne check cheyyoo.')

