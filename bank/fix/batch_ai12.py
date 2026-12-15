# fix: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd048', 'no_mobile_view', 'B', 'shop', 'വെബ്സൈറ്റ് ഫോണിൽ കാണുമ്പോൾ\nവർക്ക് ആകുന്നില്ലേ?', [('A', 'wide', 'സുരേഷേ, എന്റെ വെബ്സൈറ്റ് ഫോണിൽ തുറക്കുമ്പോൾ ടെക്സ്റ്റ് ചെറുതായി കാണുന്നു.'), ('V', 'V', 'ബിനൂ, ഫോണിൽ ശരിയായി കാണാത്തത് മൊബൈൽ റെസ്പോൺസീവ് അല്ലാത്തതുകൊണ്ടാണ്.'), ('A', 'A', 'അത് വലിയ പ്രശ്നമാണോ?'), ('V', 'wide', 'ഇപ്പോൾ അധികം ആളുകളും ഫോണിലാണ് വെബ്സൈറ്റ് കാണുന്നത്.'), ('V', 'V', 'അക്ഷരങ്ങളും ബട്ടണുകളും ഫോണിന് അനുയോജ്യമായി മാറണം.'), ('A', 'wide', 'ഇത് ഉടൻ തന്നെ ശരിയാക്കണം.')],
 'മൊബൈൽ വ്യൂ\nനിർബന്ധമായും വേണം', topics.CTAS['fix'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ഫോണിൽ കൃത്യമായി കാണുന്നുണ്ടോ എന്ന് പരിശോധിക്കാറുണ്ടോ? ഭൂരിഭാഗം പേരും മൊബൈലിലാണ് വിവരങ്ങൾ തിരയുന്നത്. ഫോൺ വ്യൂ ശരിയാക്കാൻ എന്തൊക്കെ ചെയ്യണമെന്ന് അറിയാം.',
 cap_en='Does your website look good on smartphone screens? Most customers visit websites using mobile phones. Check your mobile optimization now.',
 cap_mg='Website phonil kaniyumbol shariyaano? Ellavarum phonilaan kaanunnath. Mobiel view shariyaakkan message cheyyoo.')

duo('fxd049', 'hacked_worry', 'B', 'cafe', 'സൈറ്റിൽ സെക്യൂരിറ്റി ലോക്ക്\nഇല്ലെങ്കിൽ പ്രശ്നമാണോ?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റിന്റെ അഡ്രസ് ബാറിൽ നോട്ട സെക്യൂർ എന്ന് കാണിക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, അത് എച്ച്ടിടിപിഎസ് അഥവാ സെക്യൂരിറ്റി പാഡ് ലോക്ക് ഇല്ലാത്തതുകൊണ്ടാണ്.'), ('A', 'A', 'അത് ബിസിനസിനെ ബാധിക്കുമോ?'), ('V', 'wide', 'കസ്റ്റമേഴ്സിന് നിങ്ങളുടെ സൈറ്റിൽ വിവരങ്ങൾ നൽകാൻ പേടിയാകും.'), ('V', 'V', 'സുരക്ഷിതമായ സൈറ്റുകളിൽ മാത്രമേ ആളുകൾ വിശ്വസിച്ച് കയറൂ.'), ('A', 'wide', 'അത് ഉടൻ ശരിയാക്കാൻ പറയണം.')],
 'സെക്യൂരിറ്റി ലോക്ക്\nഉറപ്പായും വേണം', topics.CTAS['fix'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിൽ സെക്യൂരിറ്റി പാഡ് ലോക്ക് ഉണ്ടോ എന്ന് നോക്കൂ. നിങ്ങളുടെ കസ്റ്റമേഴ്സിന് സുരക്ഷിതമായി സൈറ്റ് ഉപയോഗിക്കാൻ ഇത് അത്യാവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടൂ.',
 cap_en='Does your business website have a valid HTTPS security lock? Ensure your customer data is fully safe. Message us to learn more.',
 cap_mg='Website lock undo enn nokkoo. Customer safety mukhyamaan. Kooduthal ariyaan message cheyyoo.')

duo('fxd050', 'nobody_updates', 'A', 'teashop', 'വെബ്സൈറ്റ് അപ്ഡേറ്റ് ചെയ്യാതെ\nഇട്ടാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഉണ്ടാക്കിയിട്ട് കുറെ നാളായി, അപ്ഡേറ്റ് ഒന്നും ചെയ്തിട്ടില്ല.'), ('V', 'V', 'അനൂ, പഴയ പ്ലഗിന്നുകളും തീമുകളും അപ്ഡേറ്റ് ചെയ്യാതിരുന്നാൽ സുരക്ഷാ പ്രശ്നമുണ്ടാകും.'), ('A', 'A', 'ഹാക്കിംഗ് ഭീഷണി വരുമോ?'), ('V', 'wide', 'അതെ, അപ്ഡേഷൻ ഇല്ലെങ്കിൽ സൈറ്റ് ഹാക്ക് ആകാൻ സാധ്യത കൂടുതലാണ്.'), ('V', 'V', 'കൃത്യമായി ബാക്കപ്പ് എടുക്കുകയും സോഫ്റ്റ്\u200cവെയർ അപ്ഡേറ്റ് ചെയ്യുകയും വേണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ ബാക്കപ്പ് എടുക്കാം.')],
 'അപ്ഡേഷൻ മുടക്കരുത്\nബാക്കപ്പ് കരുതുക', topics.CTAS['fix'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് അപ്ഡേറ്റ് ചെയ്യാതെ ഇടുന്നത് വലിയ സെക്യൂരിറ്റി പ്രശ്നങ്ങൾ ഉണ്ടാക്കാം. പഴയ പ്ലഗിന്നുകൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. ബിസിനസ് വെബ്സൈറ്റ് മാറ്റങ്ങൾ അറിയാൻ മെസ്സേജ് അയക്കൂ.',
 cap_en='Leaving your site out of date can create major security risks. Keep plugins updated and backed up regularly. Contact us for technical details.',
 cap_mg='Website update cheyyaathe ittaal preshnam aakum. Regular updates nadathuka. Details-naayi message cheyyoo.')

duo('fxd051', 'old_website', 'B', 'gulfoffice', 'ഡെവലപ്പർ പോയാൽ\nലോഗിൻ വിവരങ്ങൾ കിട്ടുമോ?', [('A', 'wide', 'ആസിഫേ, എന്റെ സൈറ്റ് ചെയ്തയാൾ ഇപ്പോൾ കോൺടാക്റ്റിൽ ഇല്ല, എന്ത് ചെയ്യും?'), ('V', 'V', 'ഷഹാനേ, നിങ്ങളുടെ ഡൊമെയ്നും അഡ്മിൻ ലോഗിനും നിങ്ങളുടെ കയ്യിൽ തന്നെ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'ലോഗിൻ ഇല്ലെങ്കിൽ മാറ്റങ്ങൾ വരുത്താൻ പറ്റില്ലേ?'), ('V', 'wide', 'പറ്റില്ല, ഡൊമെയ്ൻ ഓണർഷിപ്പ് നിങ്ങളുടെ പേരിൽ തന്നെ ആണെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'അല്ലെങ്കിൽ പിന്നീട് സൈറ്റിൽ ഒരു മാറ്റവും വരുത്താൻ സാധിക്കില്ല.'), ('A', 'wide', 'ഇന്ന് തന്നെ ലോഗിൻ വിവരങ്ങൾ വാങ്ങി വെക്കാം.')],
 'ബിസിനസ് നടത്തുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['fix'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ഡൊമെയ്നും ലോഗിൻ വിവരങ്ങളും നിങ്ങളുടെ സ്വന്തം കയ്യിലാണോ? വിദേശത്തോ നാട്ടിലോ ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you own your website domain and admin logins? Share this video with a friend running a business.',
 cap_mg='Website domain login ningalude kayyil undo? Business nadathunna koottukaaranu ithu ayachu kodukkoo.')

duo('fxd052', 'slow_website', 'B', 'classroom', 'സൈറ്റിലെ കോൺടാക്റ്റ് ഫോം\nവർക്ക് ചെയ്യുന്നുണ്ടോ?', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റ് വഴി മെസ്സേജുകൾ ഒന്നും വരുന്നില്ലല്ലോ.'), ('V', 'V', 'നിമ്മീ, ഫോണിലെ കോൺടാക്റ്റ് ഫോമും ബട്ടണുകളും വർക്കിംഗ് ആണോ എന്ന് ടെസ്റ്റ് ചെയ്തോ?'), ('A', 'A', 'അത് ഇടയ്ക്കിടെ ചെക്ക് ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, ഫോൺ നമ്പറും അഡ്രസ്സും ശരിയാണോ എന്നും നോക്കണം.'), ('V', 'V', 'കസ്റ്റമർ അയക്കുന്ന മെസ്സേജ് ഇമെയിലിൽ എത്തുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ ഒരു ടെസ്റ്റ് മെസ്സേജ് അയച്ചു നോക്കാം.')],
 'കോൺടാക്റ്റ് ബട്ടണുകൾ\nടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['fix'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിലെ കോൺടാക്റ്റ് ഫോമുകളും ഫോൺ നമ്പറുകളും ശരിയായി പ്രവർത്തിക്കുന്നുണ്ടോ എന്ന് ഇടയ്ക്കിടെ പരിശോധിക്കണം. സംശയങ്ങൾ തീർക്കാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Are your website contact forms and action buttons working correctly? Regularly test them to avoid losing leads. Message us for guidance.',
 cap_mg='Website-ile contact forms work cheyyunnundo enn check cheyyaarundo? Doubts ullavar message cheyyoo.')

duo('fxt053', 'slow_website', 'A', 'hotellobby', '3 കാര്യം: വെബ്സൈറ്റ്\nആരോഗ്യം ഉറപ്പാക്കാൻ', [('A', 'wide', 'ജെയ്സൺ, വെബ്സൈറ്റ് നന്നായി പ്രവർത്തിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, ആദ്യം മൊബൈൽ സ്പീഡും എച്ച്ടിടിപിഎസ് സെക്യൂരിറ്റിയും ചെക്ക് ചെയ്യുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പ്ലഗിന്നുകൾ അപ്ഡേറ്റ് ചെയ്യുകയും അഡ്മിൻ ലോഗിൻ കൈവശം വെക്കുകയും ചെയ്യുക.'), ('V', 'V', 'മൂന്നാമതായി കോൺടാക്റ്റ് ഫോമുകൾ കൃത്യമായി വർക്ക് ചെയ്യുന്നു എന്ന് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ഇന്ന് തന്നെ പരിശോധിക്കാം.')],
 'ഈ 3 കാര്യങ്ങൾ\nഇന്ന് തന്നെ ചെക്ക് ചെയ്യൂ', topics.CTAS['fix'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റിന്റെ ആരോഗ്യം നിലനിർത്താൻ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇതാ. മൊബൈൽ സ്പീഡ്, സെക്യൂരിറ്റി, ബാക്കപ്പ് എന്നിവ കൃത്യമാണോ എന്ന് പരിശോധിക്കുക. സഹായത്തിന് മെസ്സേജ് അയക്കൂ.',
 cap_en='Here are 3 critical things to maintain your website health. Check speed, security, and regular updates today. Send a message for tech tips.',
 cap_mg='Website health nokkaan ee 3 karyangal sradhikkoo. Speed, security, updates urappaakkanam. Details-naayi message cheyyoo.')

