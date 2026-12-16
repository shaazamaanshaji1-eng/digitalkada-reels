# fix: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd066', 'no_mobile_view', 'B', 'shop', 'ഫോണിൽ വെബ്സൈറ്റ്\nശരിയായി കാണുന്നില്ലേ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിന്റെ വെബ്സൈറ്റ് ഫോണിൽ തുറക്കുമ്പോൾ അക്ഷരങ്ങളൊക്കെ മുറിഞ്ഞു പോകുന്നു.'), ('V', 'V', 'ബിനൂ, പലരും സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ കമ്പ്യൂട്ടറിലെ ലുക്ക് മാത്രമാണ് നോക്കാറുള്ളത്.'), ('A', 'A', 'ഇപ്പോൾ എല്ലാവരും ഫോണിൽ അല്ലെ നോക്കുന്നത്? ഇത് വലിയ നഷ്ടമല്ലേ?'), ('V', 'wide', 'തീർച്ചയായും. മൊബൈൽ റെസ്പോൺസീവ് അല്ലാത്ത സൈറ്റുകൾ കസ്റ്റമേഴ്സിനെ മടുപ്പിക്കും.'), ('V', 'V', 'ബട്ടണുകൾ അമർത്താൻ പറ്റാത്തതും ഫോട്ടോകൾ ക്രോപ്പ് ആകുന്നതും വലിയൊരു പ്രശ്നമാണ്.'), ('A', 'wide', 'എങ്കിൽ ആദ്യം ഫോണിൽ നല്ല രീതിയിൽ കാണുന്ന പോലെ ഇത് മാറ്റണം.')],
 'ഫോണിൽ നോക്കി\nസൈറ്റ് ഉറപ്പാക്കൂ', topics.CTAS['fix'][0], theme='crm',
 cap_ml='കേരളത്തിലെ ഭൂരിഭാഗം ആളുകളും മൊബൈലിലാണ് വെബ്സൈറ്റ് നോക്കുന്നത്. നിങ്ങളുടെ സൈറ്റ് ഫോണിൽ കൃത്യമായി കാണുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക. കസ്റ്റമേഴ്സിന് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ സാധിക്കുന്നുണ്ടോ?',
 cap_en='Most people in Kerala access websites via mobile. Ensure your website is mobile-responsive. Is your site easy for customers to navigate on their phones?',
 cap_mg='Keralathile bhuribhagam aalukalum mobile-ilaann website nokkunnath. Ningalude site phonil krithyamayi kaanunnundenn urappakkuka. Customers-inu eluppathil upayogikkaan saadhikkunundo?')

duo('fxd067', 'hacked_worry', 'A', 'cafe', 'സൈറ്റിൽ പാഡ്\u200cലോക്ക് ഇല്ലേ?\nഇത് അപകടമാണ്', [('A', 'wide', 'റോഷാ, എന്റെ വെബ്സൈറ്റ് അഡ്രസ് ബാറിൽ നോട്ട് സെക്യൂർ എന്ന് കാണിക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, അത് എച്ച് ടി ടി പി എസ് എന്ന സെക്യൂരിറ്റി സർട്ടിഫിക്കറ്റ് ഇല്ലാത്തത് കൊണ്ടാണ്.'), ('A', 'A', 'അത് ഇല്ലെങ്കിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ? സൈറ്റ് വർക്ക് ആകുന്നുണ്ടല്ലോ.'), ('V', 'wide', 'കസ്റ്റമേഴ്സ് പേയ്മെന്റ് ചെയ്യാനോ ഡാറ്റ കൊടുക്കാനോ ഭയപ്പെടും, ഗൂഗിളും ഇത് ഇഷ്ടപ്പെടില്ല.'), ('V', 'V', 'ഹാക്കർമാർക്ക് വിവരങ്ങൾ ചോർത്താൻ ഈ സെക്യൂരിറ്റി ഇല്ലാത്ത സൈറ്റുകൾ എളുപ്പമാണ്.'), ('A', 'wide', 'എങ്കിൽ ഉടനെ ആ പൂട്ടും സുരക്ഷയും സൈറ്റിൽ കൊണ്ടുവരണം.')],
 'സെക്യൂരിറ്റി കൂട്ടി\nവിശ്വാസം നേടൂ', topics.CTAS['fix'][0], theme='new',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റിൽ ആ ചെറിയ പൂട്ടും HTTPS സുരക്ഷയും ഉണ്ടോ? ഇല്ലെങ്കിൽ അത് ബിസിനസ്സിനെ ബാധിച്ചേക്കാം. സെക്യൂരിറ്റി ഇല്ലാത്ത സൈറ്റുകളിൽ കസ്റ്റമേഴ്സ് പേയ്മെന്റ് ചെയ്യാൻ മടിക്കും. നിങ്ങളുടെ സൈറ്റ് സെക്യൂർ ആണോ?',
 cap_en='Does your website have the padlock and HTTPS security? Without it, customers may hesitate to make payments. Is your website showing as secure in the browser?',
 cap_mg='Ningalude websitil aa cheriya poottum HTTPS surakshayum undo? Illenkil ath businessine baadhichekkam. Security illatha site-ukalil customers payment cheyyaan madikkum. Ningalude site secure aano?')

duo('fxd070', 'old_website', 'A', 'teashop', 'സൈറ്റിലെ ഫോൺ നമ്പർ\nപഴയതാണോ?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റിൽ നോക്കി ആരും വിളിക്കുന്നില്ല, എന്താണെന്ന് മനസ്സിലാകുന്നില്ല.'), ('V', 'V', 'അനൂ, സൈറ്റിലെ ഫോൺ നമ്പറും അഡ്രസ്സും വർക്കിംഗ് ആണോ എന്ന് ഇടക്ക് നോക്കാറുണ്ടോ?'), ('A', 'A', 'അത് മാറ്റാൻ മറന്നു പോയി, പഴയ ആരുടെയോ നമ്പറാണ് അതിൽ ഉള്ളത്.'), ('V', 'wide', 'കസ്റ്റമേഴ്സ് വിളിച്ചിട്ട് കിട്ടിയില്ലെങ്കിൽ അവർ വേറെ കടയിലേക്ക് പോകും.'), ('V', 'V', 'കോൺടാക്റ്റ് ഫോമുകൾ മെയിലിലേക്ക് വരുന്നുണ്ടെന്നും ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ സൈറ്റിലെ വിവരങ്ങൾ ഒന്ന് അപ്ഡേറ്റ് ചെയ്യാൻ പറയാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['fix'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റിലെ കോൺടാക്റ്റ് വിവരങ്ങൾ കൃത്യമാണോ എന്ന് പരിശോധിക്കുക. പഴയ നമ്പറുകൾ ബിസിനസ് നഷ്ടപ്പെടാൻ കാരണമാകും. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Check if the contact information on your website is accurate. Outdated numbers can lead to loss of business. Send this video to a friend who is starting a new shop.',
 cap_mg='Ningalude websitile contact vivarangal krithyamaano enn parishodhikku. Pazhaya numberukal business nashtappadan kaaranamakum. Puthiya shop thudanguna ningalude suhruthinu ee video ayachu kodukkoo.')

