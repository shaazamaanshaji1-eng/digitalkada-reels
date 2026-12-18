# uiux: written by a free AI (openrouter / google/gemma-4-26b-a4b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd139', 'startup_founder', 'A', 'office', 'യുഐയും യുഎക്സും തമ്മിൽ വ്യത്യാസമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബിസിനസ്സിന് ആപ്പ് ഉണ്ടാക്കുമ്പോൾ യുഐയും യുഎക്സും തമ്മിൽ വ്യത്യാസമുണ്ടോ?'), ('V', 'V', 'നേഹേ, യുഐ എന്നാൽ സ്ക്രീനുകൾ കാണാൻ എങ്ങനെയുണ്ട് എന്നതാണ്.'), ('A', 'A', 'അപ്പോൾ യുഎക്സ് എന്താണ്?'), ('V', 'wide', 'ഒരു ആപ്പ് ഉപയോഗിക്കുമ്പോൾ അത് എത്രത്തോളം എളുപ്പമാണ് എന്നതാണ് യുഎക്സ്.'), ('V', 'V', 'കാണാൻ നല്ലതാണെങ്കിലും ഉപയോഗിക്കാൻ ബുദ്ധിമുട്ടാണെങ്കിൽ അത് പരാജയമാണ്.'), ('A', 'wide', 'അതായത് ഡിസൈൻ രണ്ട് കാര്യമാണല്ലേ?')],
 'കാണാൻ നല്ലത് മാത്രമല്ല\nഉപയോഗിക്കാൻ എളുപ്പവും വേണം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് ആപ്പിന് നല്ല യുഐയും യുഎക്സും ഉണ്ടോ? വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ ഇവ രണ്ടും ശ്രദ്ധിക്കണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Do you know the difference between UI and UX? Both are crucial for your business app or website. Want to learn more?',
 cap_mg='Ningalude business appinu nalla UIyum UXum undo? Website allenkil app design cheyyumpol ivara randum shraddhikkanam. Ithinekkurich kooduthal ariyanamo?')

duo('uxt143', 'product_team', 'A', 'canteen', '3 കാര്യം: മികച്ച ഡിസൈൻ ലഭിക്കാൻ', [('A', 'wide', 'അമലേ, മികച്ച ഡിസൈൻ ലഭിക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ആതിരേ, ആദ്യമായി, ബട്ടണുകളും എഴുത്തുകളും വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തേത്?'), ('V', 'wide', 'രണ്ടാമത്, ചെറിയ ഫോണുകളിൽ ഉപയോഗിക്കാൻ എളുപ്പമായിരിക്കണം.'), ('V', 'V', 'മൂന്നാമത്, എല്ലാ പേജുകളിലും ഒരേ രീതിയിലുള്ള ലേഔട്ട് വേണം.'), ('A', 'wide', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ മതിയാകുമോ?')],
 'വ്യക്തതയും ലളിതവും\nമികച്ച ഡിസൈനിന്', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='മികച്ച വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ഡിസൈൻ ലഭിക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ലളിതമായ ഡിസൈൻ ആണ് എപ്പോഴും നല്ലത്. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Follow these 3 things for a great website or app design. Simple design is always better. Do you notice these?',
 cap_mg='Mikacha website allenkil app design labhikkan ee 3 karyangal shraddhikkoo. Lalithamaya design aanu eppozhum nallath. Ningal ithu shraddhikkarundo?')

duo('uxd144', 'startup_founder', 'A', 'teashop', 'ഡിസൈൻ മാറ്റാൻ ഇത്ര താമസം എന്തുകൊണ്ട്?', [('A', 'wide', 'വിഷ്ണൂ, ആപ്പ് നിർമ്മിച്ചു കഴിഞ്ഞപ്പോൾ ഡിസൈൻ മാറ്റാൻ ഇത്ര താമസം എന്തിനാണ്?'), ('V', 'V', 'അനൂ, കോഡ് എഴുതിക്കഴിഞ്ഞാൽ മാറ്റങ്ങൾ വരുത്താൻ പ്രയാസമാണ്.'), ('A', 'A', 'അപ്പോൾ എങ്ങനെയാണു ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ആദ്യം ഫിഗ്മയിൽ പ്രോട്ടോടൈപ്പ് ചെയ്ത് എല്ലാം ശരിയാണെന്ന് ഉറപ്പുവരുത്തണം.'), ('V', 'V', 'അതിനുശേഷം മാത്രം കോഡിംഗിലേക്ക് കടന്നാൽ മതി.'), ('A', 'wide', 'അപ്പോൾ മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം എന്നാണല്ലോ?')],
 'കോഡിംഗിന് മുൻപ്\nഡിസൈൻ ഉറപ്പിക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് ആപ്പിൽ ഡിസൈൻ മാറ്റാൻ വൈകുന്നുണ്ടോ? കോഡിംഗിന് മുൻപ് ഡിസൈൻ കൃത്യമാക്കുന്നത് സമയം ലാഭിക്കാൻ സഹായിക്കും. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is it taking too long to change designs in your app? Finalizing design before coding saves time. Send this to a friend starting a shop.',
 cap_mg='Ningalude business appil design mattan vaikunundo? Codinginu munpu design krithyamakkunnath samayam labhikkan sahayikkum. Ith ningalude suhruthinu ayachu kodukkoo.')

duo('uxd145', 'nri_business', 'B', 'hotellobby', 'ആപ്പ് ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'ജെയ്സൺ, പുതിയൊരു ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ ഡിസൈൻ എങ്ങനെയായിരിക്കണം?'), ('V', 'V', 'നീതൂ, ഉപഭോക്താക്കൾക്ക് എളുപ്പത്തിൽ സാധനങ്ങൾ കണ്ടെത്താൻ കഴിയണം.'), ('A', 'A', 'അതിന് എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'വലിയ ബട്ടണുകളും വായിക്കാൻ എളുപ്പമുള്ള ഫോണ്ടുകളും ഉപയോഗിക്കണം.'), ('V', 'V', 'സ്റ്റെപ്പുകൾ കുറച്ച് ഷോപ്പിംഗ് പ്രക്രിയ ലളിതമാക്കണം.'), ('A', 'wide', 'അപ്പോൾ ലളിതമായ ഡിസൈൻ ആണ് പ്രധാനം.')],
 'ലളിതമായ ഡിസൈൻ\nഉപഭോക്താക്കളെ അടുപ്പിക്കും', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='പുതിയ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്നവർ ശ്രദ്ധിക്കാൻ. ഡിസൈൻ ലളിതമാക്കുന്നത് ഉപഭോക്താക്കൾക്ക് ഷോപ്പിംഗ് എളുപ്പമാക്കും. ഇത് ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Attention to those starting a new online shop. Simple design makes shopping easier for customers. Send this to your brother in the Gulf.',
 cap_mg='Puthiya online shop thudangunnavar shraddhikkan. Design lalithamakkyunnath upabhokthakkalkku shopping eluppamakkiyum. Ith Gulfilulla ningalude suhruthinu ayachu kodukkoo.')

