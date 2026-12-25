# fix: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd149', 'no_mobile_view', 'A', 'cafe', 'സൈറ്റ് മൊബൈലിൽ കണ്ടാൽ\nഇതാണോ അവസ്ഥ?', [('A', 'wide', 'റോഷാ, എന്റെ ബിസിനസ് വെബ്സൈറ്റ് ഫോണിൽ തുറക്കുമ്പോൾ അക്ഷരങ്ങൾ ഒക്കെ മാറി കിടക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, മൊബൈൽ ഫ്രണ്ട്ലി അല്ലാത്തത് കൊണ്ടാണ് ലേഔട്ട് ടെക്സ്റ്റുകൾ ഇങ്ങനെ മാറിപ്പോകുന്നത്.'), ('A', 'A', 'കമ്പ്യൂട്ടറിൽ നോക്കുമ്പോൾ കുഴപ്പമൊന്നും ഇല്ലല്ലോ.'), ('V', 'wide', 'ഭൂരിഭാഗം ആളുകളും ഫോണിലൂടെയാണ് ഇന്റർനെറ്റ് ഉപയോഗിക്കുന്നത്.'), ('V', 'V', 'ഫോൺ സ്ക്രീന് അനുയോജ്യമായി ഡിസൈൻ ചെയ്തില്ലെങ്കിൽ ഫോൺ നമ്പറുകൾ കാണാൻ കഴിയില്ല.'), ('A', 'wide', 'ഉടനെ തകരാറുകൾ മാറ്റി മൊബൈൽ ഫോണിന് അനുയോജ്യമാക്കണം.')],
 'മൊബൈൽ വ്യൂ ഇല്ലെങ്കിൽ\nകസ്റ്റമേഴ്സ് പോകും', topics.CTAS['fix'][0], theme='crm',
 cap_ml='ഇന്നത്തെ കാലത്ത് ഭൂരിഭാഗം ആളുകളും വെബ്സൈറ്റുകൾ കാണുന്നത് മൊബൈൽ ഫോണുകളിലാണ്. അതിനാൽ സ്ക്രീൻ സൈസിന് അനുയോജ്യമായ ഡിസൈൻ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഇല്ലെങ്കിൽ വരുന്ന ആളുകൾ പെട്ടെന്ന് ഇറങ്ങിപ്പോകും. നിങ്ങളുടെ വെബ്സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്ലി ആണോ?',
 cap_en='Most users access websites via mobile phones today. Ensure your website design adapts seamlessly to screen sizes. Is your site fully mobile friendly?',
 cap_mg='Innukalath ellavarum mobile-ilaanu website kaanunnath. Athukond mobile-in anusarichu design ullath aanenn urappaakkuk. Ningalude website mobile-il sarikakum kaanunundo?')

duo('fxd153', 'slow_website', 'A', 'home', 'കസ്റ്റമർ കാണും മുൻപ്\nഇത് പരിശോധിക്കൂ', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വഴി ഓർഡറുകൾ കുറവാണ്, വെബ്സൈറ്റിൽ എന്തെങ്കിലും തകരാർ കാണുമോ?'), ('V', 'V', 'സ്നേഹേ, കോൺടാക്റ്റ് ഫോമുകളും ഫോൺ നമ്പറുകളും വർക്കിംഗ് ആണോ എന്ന് നേരിട്ട് ചെക്ക് ചെയ്യണം.'), ('A', 'A', 'ലിങ്കുകൾ ഒക്കെ വർക്ക് ചെയ്യുന്നുണ്ടോ എന്ന് നോക്കിയാൽ മതിയോ?'), ('V', 'wide', 'അഡ്രസ്സും നമ്പറുകളും പഴയതാണെങ്കിൽ ഉപഭോക്താക്കൾക്ക് മെസ്സേജ് അയക്കാൻ പറ്റില്ല.'), ('V', 'V', 'അയക്കുന്ന മെസ്സേജുകൾ നോട്ടിഫിക്കേഷൻ ആയി വരുന്നുണ്ടോ എന്ന് സ്വയം ടെസ്റ്റ് ചെയ്യുക.'), ('A', 'wide', 'ഒരു മെസ്സേജ് അയച്ച് ഫോം ശരിയാണോ എന്ന് ഇപ്പോൾ നോക്കാം.')],
 'കോൺടാക്റ്റ് വിവരങ്ങൾ\nകൃത്യമായിരിക്കണം', topics.CTAS['fix'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റിലെ ഫോണ നമ്പറുകൾ, ഇമെയിൽ, കോൺടാക്റ്റ് ഫോമുകൾ എന്നിവ പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഇടയ്ക്കിടെ പരിശോധിച്ച് ഉറപ്പുവരുത്തുക. തെറ്റായ വിവരങ്ങൾ കാരണം ബിസിനസ്സ് അവസരങ്ങൾ നഷ്ടപ്പെടാം. നിങ്ങളുടെ സൈറ്റിലെ കോൺടാക്റ്റ് ഫോം ലാസ്റ്റ് എപ്പോഴാണ് ചെക്ക് ചെയ്തത്?',
 cap_en='Regularly test the contact forms and numbers on your website. Broken links or invalid forms cost valuable customer inquiries. Have you tested your website contact form recently?',
 cap_mg='Website-ile contact form-um phone number-um work cheyyunundenn urappaakkuk. Inquiries nashtapedaathirikkaan ith kaalaakaalangalil test cheyyaam. Ningalude contact details okke correct aano?')
