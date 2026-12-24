# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd204', 'website_owner', 'A', 'hotellobby', 'ആപ്പ് ഡിസൈനിൽ നിറം മാത്രമാണോ പ്രധാനം?', [('A', 'wide', 'ജെയ്സൺ, വെബ്സൈറ്റ് ഡിസൈൻ ചെയ്യാൻ നല്ല കളറുകൾ മാത്രം എടുത്താൽ മതിയോ?'), ('V', 'V', 'നീതൂ, പോരാ, നല്ല ഡിസൈൻ എന്നാൽ നിറങ്ങൾ മാത്രമല്ല.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെയാണ് ഡിസൈനിൽ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'എല്ലാ വയസ്സിലുള്ളവർക്കും എളുപ്പത്തിൽ വായിക്കാനും ബട്ടണുകൾ അമർത്താനും സാധിക്കണം.'), ('V', 'V', 'ചെറിയ ഫോണുകളിലും കാര്യങ്ങൾ വ്യക്തമായി കാണാൻ പറ്റുന്നതാണ് നല്ല ഡിസൈൻ.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി നിറം മാത്രം നോക്കി ഡിസൈൻ മാറ്റില്ല.')],
 'നിറം മാത്രമല്ല\nഉപയോഗവും പ്രധാനം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഒരു വെബ്സൈറ്റോ ആപ്പോ ഡിസൈൻ ചെയ്യുമ്പോൾ നല്ല നിറങ്ങൾ മാത്രം നോക്കിയാൽ പോരാ. ഏത് ഫോണിലും എളുപ്പത്തിൽ വായിക്കാനും ഉപയോഗിക്കാനും പറ്റുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം. വെബ്സൈറ്റ് ഡിസൈൻ മാറ്റാൻ പ്ലാനുണ്ടോ?',
 cap_en='Good design is more than just attractive colors. Ensure your website is easy to read and navigate on all phone sizes. Are you planning a website redesign?',
 cap_mg='Oru website-o app-o design cheyyumbol nalla nirangal maathram nokkiyaal poora. Ethu phonilum eluppathil vaayikkaanum upayogikkaanum pattunnundennu urappaakkanam. Website design maattaan plan-undo?')

duo('uxd206', 'nri_business', 'A', 'gulfoffice', 'ദുബായിൽ കടയുള്ള സുഹൃത്ത് അറിയാൻ', [('A', 'wide', 'ആസിഫേ, എന്റെ ബിസിനസ്സിന് വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ഡിസൈനിൽ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ഷഹാനേ, ഫോണിൽ സ്ക്രീൻ ചെറുതാണെങ്കിലും വിവരങ്ങൾ വായിക്കാൻ വ്യക്തത വേണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെ കാര്യങ്ങൾ പ്ലാൻ ചെയ്യണം?'), ('V', 'wide', 'എത്ര പേജുകൾ വേണം, എന്തൊക്കെ ഫീച്ചറുകൾ വേണം എന്നത് പ്രോജക്റ്റിന് അനുസരിച്ച് മാറും.'), ('V', 'V', 'കൃത്യമായി എന്തൊക്കെ വേണം എന്ന് ആദ്യം തന്നെ തിരുമാനിക്കുന്നത് സമയം ലാഭിക്കും.'), ('A', 'wide', 'ആവശ്യമായ ഫീച്ചറുകൾ വ്യക്തമാക്കി ഞാൻ ഡിസൈനറോട് സംസാരിക്കാം.')],
 'ബിസിനസ്സ് തുടങ്ങുന്ന\nഗൾഫിലെ സുഹൃത്തിന് അയക്കൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='ഗൾഫിൽ പുതിയ ബിസിനസ്സ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്കായി ഇത് ഷെയർ ചെയ്യൂ. ആവശ്യങ്ങൾ വ്യക്തമായി പ്ലാൻ ചെയ്ത് ഡിസൈൻ ചെയ്യാം. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഷെയർ ചെയ്യൂ.',
 cap_en='Share this with a friend planning to launch a business or website in the Gulf. Planning layout early saves time. Send this to a friend starting a shop.',
 cap_mg='Gulf-il puthiya business allenkil website thudangaan plan cheyyunna suhruthukalkkaayi ithu share cheyyu. Aavashyangal vyakthamaayi plan cheythu design cheyyaam. Puthiya kada thudangunna suhruthinu share cheyyu.')

duo('uxd207', 'app_owner', 'B', 'canteen', 'ഡിസൈൻ ചെയ്യാൻ എത്ര സമയമെടുക്കും?', [('A', 'wide', 'അമലേ, ആപ്പ് ഡിസൈൻ ചെയ്യാൻ ഇത്രയും ദിവസങ്ങൾ എടുക്കുമോ?'), ('V', 'V', 'ആതിരേ, ഡിസൈൻ സമയം തീരുമാനിക്കുന്നത് സ്ക്രീനുകളുടെ എണ്ണവും ഫീച്ചറുകളും നോക്കിയാണ്.'), ('A', 'A', 'അത് മാറ്റാൻ പറ്റില്ലേ?'), ('V', 'wide', 'കൂടുതൽ സങ്കീർണ്ണമായ ഫീച്ചറുകൾ ഉണ്ടെങ്കിൽ കൂടുതൽ സമയം വേണ്ടിവരും.'), ('V', 'V', 'ആദ്യം ആവശ്യങ്ങൾ വ്യക്തമായി തീരുമാനിച്ചാൽ സമയബന്ധിതമായി ഡിസൈൻ പൂർത്തിയാക്കാം.'), ('A', 'wide', 'ഞാൻ ആവശ്യങ്ങൾ കൃത്യമായി പട്ടികപ്പെടുത്താം.')],
 'ഫീച്ചറുകൾക്കനുസരിച്ച്\nസമയം മാറുന്നു', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഒരു ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് ഡിസൈൻ ചെയ്യാനെടുക്കുന്ന സമയം അതിലെ ഫീച്ചറുകളെ ആശ്രയിച്ചിരിക്കുന്നു. പ്രോജക്റ്റ് തുടങ്ങുന്നതിന് മുൻപ് ആവശ്യങ്ങൾ തീരുമാനിക്കുക. നിങ്ങളുടെ ഡിസൈൻ പ്ലാൻ തയ്യാറാണോ?',
 cap_en='The timeline for designing an app depends on the number of screens and complexity of features. Clearly map out your needs first. Is your design plan ready?',
 cap_mg='Oru app allenkil website design cheyyaanedukkunna samayam athile feature-ukale aashrayichirikkunnu. Project thudangunnathinu munpu aavashyangal theerumaanikkuka. Ninkalude design plan thayaaraano?')

