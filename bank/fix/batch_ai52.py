# fix: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd231', 'slow_website', 'A', 'cafe', 'ഫോൺ ഡാറ്റയിൽ വെബ്സൈറ്റ്\nസ്ലോ ആണോ?', [('A', 'wide', 'റോഷാ, മൊബൈൽ ഡാറ്റയിൽ എൻ്റെ വെബ്സൈറ്റ് ലോഡ് ആകാൻ ഒത്തിരി സമയം എടുക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, ഗൂഗിൾ പേജ് സ്പീഡ് ഇൻസൈറ്റ്സ് വഴി സ്പീഡ് സൗജന്യമായി ടെസ്റ്റ് ചെയ്യാം.'), ('A', 'A', 'സ്പീഡ് കുറഞ്ഞാൽ കസ്റ്റമേഴ്സ് സൈറ്റ് ഉപേക്ഷിച്ചു പോകുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഫോണിൽ വേഗത്തിൽ തുറക്കാത്ത സൈറ്റുകൾ ആളുകൾ പെട്ടെന്ന് ക്ലോസ് ചെയ്യും.'), ('V', 'V', 'കൂടാതെ കോൺടാക്റ്റ് ബട്ടണുകൾ കൃത്യമായി വർക്ക് ചെയ്യുന്നുണ്ടോ എന്നും പരിശോധിക്കണം.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ സ്പീഡ് ചെക്ക് ചെയ്തു നോക്കാം.')],
 'മൊബൈൽ സ്പീഡ്\nകൃത്യമായി പരിശോധിക്കൂ', topics.CTAS['fix'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് മൊബൈൽ ഡാറ്റയിൽ വേഗത്തിൽ ലോഡ് ചെയ്യുന്നുണ്ടോ എന്ന് പരിശോധിക്കൂ. ഗൂഗിൾ പേജ് സ്പീഡ് ഇൻസൈറ്റ്സ് ഉപയോഗിച്ച് സ്പീഡ് അറിയാം. നിങ്ങളുടെ വെബ്സൈറ്റ് സ്പീഡ് ചെക്ക് ചെയ്തോ?',
 cap_en='Check if your business website loads fast on mobile data using PageSpeed Insights. Have you checked your website speed?',
 cap_mg='Nangalude website mobile data-yil vegathil load cheyyunnundo enn nokkoo. PageSpeed Insights vazhi speed check cheyyaam. Website speed check cheytho?')

duo('fxd232', 'no_mobile_view', 'B', 'shop', 'മൊബൈലിൽ സൈറ്റ് തുറക്കുമ്പോൾ\nടെക്സ്റ്റ് മാറുന്നുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, ഫോണിൽ തുറക്കുമ്പോൾ എൻ്റെ വെബ്സൈറ്റിലെ അക്ഷരങ്ങൾ ചെറുതായി പോകുന്നു.'), ('V', 'V', 'ബിനൂ, മൊബൈൽ സ്ക്രീനിന് അനുയോജ്യമായ രീതിയിൽ സൈറ്റ് ഡിസൈൻ ചെയ്യാത്തതുകൊണ്ടാണ്.'), ('A', 'A', 'ഇത് മാറ്റിയെടുക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'എല്ലാ സ്ക്രീനുകളിലും ലേഔട്ട് ശരിയായി കാണുന്നു എന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'ഫോണിലൂടെ എത്തുന്ന കസ്റ്റമേഴ്സിന് വിവരങ്ങൾ വായിക്കാൻ പ്രയാസമുണ്ടാകരുത്.'), ('A', 'wide', 'ഇന്ന് തന്നെ ഡിസൈൻ മൊബൈൽ ഫ്രണ്ട്\u200cലി ആക്കാം.')],
 'മൊബൈൽ ലേഔട്ട്\nകൃത്യമാക്കൂ', topics.CTAS['fix'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റുകൾ ഫോണിൽ തുറക്കുമ്പോൾ ലേഔട്ട് മാറാതിരിക്കാൻ ശ്രദ്ധിക്കണം. മൊബൈൽ സ്ക്രീനിൽ ഫോണ്ട് വലുപ്പവും ബട്ടണുകളും വ്യക്തമായിരിക്കണം. നിങ്ങളുടെ വെബ്സൈറ്റ് ഫോണിൽ ശരിയായി കാണുന്നുണ്ടോ?',
 cap_en='Ensure your website is responsive and displays properly on all mobile screen sizes. Does your website open properly on phones?',
 cap_mg='Website phones-il thurakkumbol layout maaraathirikkaan dhyaanikkoo. Mobile screen-il ellaam spashtham aano? Ningalude website mobile-il correct aano?')

duo('fxd233', 'hacked_worry', 'A', 'office', 'പാഡ്\u200cലോക്ക് ഇല്ലാത്ത സൈറ്റ്\nസെക്യൂർ ആണോ?', [('A', 'wide', 'രാഹുലേ, എൻ്റെ വെബ്സൈറ്റിൻ്റെ പേരിന് അടുത്ത് പൂട്ടിൻ്റെ അടയാളം കാണുന്നില്ല.'), ('V', 'V', 'നേഹേ, എച്ച് ടി ടി പി എസ് ഇല്ലെങ്കിൽ സൈറ്റ് സുരക്ഷിതമല്ല എന്ന് ബ്രൗസർ കാണിക്കും.'), ('A', 'A', 'ഇത് സെക്യൂരിറ്റിയെ ബാധിക്കുമോ?'), ('V', 'wide', 'അതെ, കസ്റ്റമേഴ്സ് നൽകുന്ന വിവരങ്ങൾ ചോരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'പാഡ്\u200cലോക്ക് ഇല്ലാത്ത സൈറ്റുകളിൽ ആളുകൾ ഫോം പൂരിപ്പിക്കാൻ മടിക്കും.'), ('A', 'wide', 'ഉടനെ സെക്യൂരിറ്റി സർട്ടിഫിക്കറ്റ് ആക്റ്റീവ് ആക്കാം.')],
 'പാഡ്\u200cലോക്ക് സെക്യൂരിറ്റി\nഉറപ്പാക്കൂ', topics.CTAS['fix'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിൽ എച്ച് ടി ടി പി എസ് പാഡ്\u200cലോക്ക് ഉണ്ടെന്ന് ഉറപ്പാക്കുക. സുരക്ഷിതമല്ലാത്ത വെബ്സൈറ്റുകളിൽ ഉപഭോക്താക്കൾ വിവരങ്ങൾ നൽകില്ല. നിങ്ങളുടെ സൈറ്റിൽ പാഡ്\u200cലോക്ക് ഉണ്ടോ?',
 cap_en='Make sure your website has HTTPS padlock enabled for security. Does your website display the secure padlock icon?',
 cap_mg='Website-il HTTPS padlock undennu urappaakkoo. Security illaatha site-ukalil aalukal details nalkilla. Ningalude site-il padlock undo?')

duo('fxd234', 'old_website', 'A', 'teashop', 'ഡൊമൈൻ ഡെവലപ്പറുടെ പേരിൽ\nആയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഉണ്ടാക്കിയയാൾ മാറി, ഡൊമൈൻ എൻ്റെ പേരിൽ അല്ല എന്ന് അറിഞ്ഞു.'), ('V', 'V', 'അനൂ, ഡൊമൈൻ ഉടമസ്ഥാവകാശം നിങ്ങളുടെ സ്വന്തം മെയിൽ ഐഡിയിൽ തന്നെയായിരിക്കണം.'), ('A', 'A', 'അല്ലെങ്കിൽ എന്താണ് പ്രശ്നം വരിക?'), ('V', 'wide', 'അഡ്മിൻ ആക്സസ് ഇല്ലെങ്കിൽ സൈറ്റിൽ മാറ്റങ്ങൾ വരുത്താൻ കഴിയില്ല.'), ('V', 'V', 'അഡ്മിൻ ലോഗിൻ വിവരങ്ങളും ബാക്കപ്പും എപ്പോഴും സ്വന്തം കൈവശം സൂക്ഷിക്കണം.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ ഡൊമൈൻ എൻ്റെ മെയിലിലേക്ക് മാറ്റാം.')],
 'ഡൊമൈൻ ഓണർഷിപ്പ്\nകൈവശം വെക്കൂ', topics.CTAS['fix'][0], theme='faq',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റിൻ്റെ ഡൊമൈൻ എപ്പോഴും നിങ്ങളുടെ സ്വന്തം പേരിലും മെയിൽ ഐഡിയിലും വാങ്ങാൻ ശ്രദ്ധിക്കുക. അഡ്മിൻ ലോഗിൻ നിങ്ങളുടെ പക്കൽ ഉണ്ടോ?',
 cap_en='Always ensure the website domain is registered under your own business email address. Do you have full admin access to your domain?',
 cap_mg='Business website-nte domain eppozhum ningalude swantham email-il vaanguka. Admin login ningalude kayyil undo?')

duo('fxd236', 'old_website', 'B', 'gulfoffice', 'ലോഗിൻ വിവരങ്ങൾ\nകയ്യിലില്ലെങ്കിൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ആസിഫേ, പഴയ വെബ്സൈറ്റിൽ അഡ്രസ് മാറ്റണം, പക്ഷെ ലോഗിൻ കയ്യിലില്ല.'), ('V', 'V', 'ഷഹാനേ, ഹോസ്റ്റിംഗും അഡ്മിൻ പാനൽ ലോഗിനും ബിസിനസ് ഉടമയുടെ കയ്യിൽ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'ലോഗിൻ ഇല്ലാതെ മാറ്റങ്ങൾ വരുത്താൻ പറ്റിയില്ലെങ്കിലോ?'), ('V', 'wide', 'ഫോൺ നമ്പറും അഡ്രസ്സും തെറ്റായി തുടർന്നാൽ കസ്റ്റമേഴ്സ് വഴിതെറ്റിപ്പോകും.'), ('V', 'V', 'പ്രധാനപ്പെട്ട ഡാറ്റയുടെ ബാക്കപ്പ് ഫയലുകൾ എപ്പോഴും ബാക്കപ്പ് ചെയ്തു വെക്കണം.'), ('A', 'wide', 'ലോഗിൻ വിവരങ്ങൾ ഉടൻ കണ്ടെത്താൻ വഴി നോക്കാം.')],
 'അഡ്മിൻ ലോഗിൻ\nസൂക്ഷിച്ചു വെക്കൂ', topics.CTAS['fix'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് അഡ്മിൻ ലോഗിൻ വിവരങ്ങളും ഹോസ്റ്റിംഗ് വിവരങ്ങളും ഉടമയുടെ കൈവശം ഉണ്ടായിരിക്കണം. ഫോൺ നമ്പറും വിലാസവും സൈറ്റിൽ ശരിയാണോ എന്ന് പരിശോധിക്കുക. നിങ്ങളുടെ സൈറ്റിൽ അഡ്രസ് ശരിയാണോ?',
 cap_en='Always keep website login credentials and hosting control with you. Is your business address updated on your website?',
 cap_mg='Website admin login details-um hosting details-um ningalude kayyil undaayirikkanam. Site-ile phone number-um address-um correct aano?')

duo('fxt237', 'slow_website', 'B', 'canteen', '3 കാര്യം:\nവെബ്സൈറ്റ് പെർഫോമൻസ് നോക്കാൻ', [('A', 'wide', 'അമലേ, വെബ്സൈറ്റ് നന്നായി വർക്ക് ചെയ്യുന്നുണ്ടോ എന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'ആതിരേ, ആദ്യമായി മൊബൈൽ ഡാറ്റയിൽ വെബ്സൈറ്റ് വേഗത്തിൽ തുറക്കുന്നുണ്ടോ എന്ന് നോക്കൂ.'), ('V', 'V', 'രണ്ടാമതായി എച്ച് ടി ടി പി എസ് പാഡ്\u200cലോക്ക് സെക്യൂരിറ്റി ഉണ്ടോ എന്ന് പരിശോധിക്കണം.'), ('A', 'wide', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'V', 'കോൺടാക്റ്റ് ഫോമുകളും ഫോൺ നമ്പറുകളും ശരിയായി പ്രവർത്തിക്കുന്നു എന്ന് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഇന്ന് തന്നെ ചെക്ക് ചെയ്യാം.')],
 'സൈറ്റ് ഹെൽത്ത്\nചെക്ക് ചെയ്യൂ', topics.CTAS['fix'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് പെർഫോമൻസ് ഉറപ്പാക്കാൻ 3 കാര്യങ്ങൾ നോക്കൂ: മൊബൈൽ സ്പീഡ്, എച്ച് ടി ടി പി എസ് പാഡ്\u200cലോക്ക്, വർക്കിംഗ് കോൺടാക്റ്റ് ഫോമുകൾ. നിങ്ങളുടെ വെബ്സൈറ്റ് ഹെൽത്ത് ചെക്ക് ചെയ്തോ?',
 cap_en='Check these 3 key points for website performance: mobile speed, HTTPS padlock, and working contact forms. Have you checked your website health?',
 cap_mg='Website performance urappaakkaan 3 karyangal: mobile speed, HTTPS padlock, working contact forms. Ningalude site health check cheytho?')

