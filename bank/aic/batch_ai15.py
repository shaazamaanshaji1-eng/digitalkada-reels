# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd064', 'busy_owner', 'B', 'office', 'എഐക്ക് റൂൾസ് കൊടുക്കാതെ \nവിട്ടാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'രാഹുലേ, എഐ സിസ്റ്റത്തിന് പ്രത്യേകിച്ച് റൂൾസ് ഒന്നും കൊടുത്തില്ലെങ്കിൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'നേഹേ, വലിയ പിശകുകൾ വരാൻ സാധ്യതയുണ്ട്, ബിസിനസ്സിന് ഗുണകരമല്ലാത്ത കാര്യങ്ങൾ വന്നേക്കാം.'), ('A', 'A', 'അതായത് എഐക്ക് സ്വന്തമായി തീരുമാനം എടുക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ഇല്ല, എഐ ഒരു ടൂൾ മാത്രമാണ്, എന്ത് പറയണം എന്നത് നമ്മൾ തീരുമാനിക്കണം.'), ('V', 'V', 'റൂൾസ് ഇല്ലെങ്കിൽ ഒരേ കാര്യങ്ങൾ തന്നെ വീണ്ടും വീണ്ടും വരാനും തെറ്റായ വിവരം നൽകാനും സാധ്യതയുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ സിസ്റ്റം സെറ്റ് ചെയ്യുമ്പോൾ തന്നെ കൃത്യമായ നിർദ്ദേശങ്ങൾ നൽകണം.')],
 'എഐക്ക് കൃത്യമായ\nനിർദ്ദേശങ്ങൾ നൽകുക', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ സിസ്റ്റം ഉപയോഗിക്കുമ്പോൾ കൃത്യമായ ഗൈഡ്\u200cലൈൻസ് നൽകേണ്ടത് അത്യാവശ്യമാണ്. ബിസിനസ് ഓട്ടോമേഷനിൽ നിങ്ങൾ ഇത്തരം പിശകുകൾ വരുത്താറുണ്ടോ? ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Setting clear guidelines is essential when using AI systems. Are you making these mistakes in business automation? Want to know more?',
 cap_mg='AI system upayogikkumpol krithyamaya guidelines nalkendath athyavashyamanu. Business automation-il ningal itharam pishakukal varutharundo? Ithinekkurichu kooduthal ariyano?')

duo('acd065', 'agency', 'B', 'cafe', 'എഐ ഗ്രാഫിക്സ് ഓട്ടോമേഷൻ \nസാധ്യമാണോ?', [('A', 'wide', 'റോഷാ, സോഷ്യൽ മീഡിയ പോസ്റ്റുകൾക്കുള്ള ഗ്രാഫിക്സ് എഐ വഴി തനിയെ ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, പറ്റും, ലളിതമായ ഗ്രാഫിക്സുകൾ ഓട്ടോമേറ്റഡ് ആയി തയ്യാറാക്കാൻ ഇപ്പോൾ ടൂളുകൾ ഉണ്ട്.'), ('A', 'A', 'അപ്പോൾ ഡിസൈനറുടെ ആവശ്യം കഴിയില്ലേ?'), ('V', 'wide', 'ഇല്ല, എഐ ഉണ്ടാക്കുന്ന ഡിസൈനുകൾ ബിസിനസ് ബ്രാൻഡിംഗിന് ചേരുന്നുണ്ടോ എന്ന് നോക്കണം.'), ('V', 'V', 'ഓരോ പ്രോജക്റ്റിന്റെയും സ്വഭാവം അനുസരിച്ച് ഇതിന്റെ ഫീച്ചറുകൾ മാറിക്കൊണ്ടിരിക്കും.'), ('A', 'wide', 'അപ്പോൾ ഒരു സിസ്റ്റം ഉണ്ടാക്കി എഐയെ കൊണ്ട് പണിയെടുപ്പിക്കാം അല്ലേ?')],
 'ഡിസൈൻ സിസ്റ്റം\nഎഐ വഴി എളുപ്പമാക്കാം', topics.CTAS['aic'][0], theme='new',
 cap_ml='ഗ്രാഫിക്സ് ഡിസൈനിംഗിൽ എഐ കൊണ്ടുവരുന്ന മാറ്റങ്ങൾ ശ്രദ്ധേയമാണ്. കേരളത്തിലെ ഏജൻസികൾക്ക് ഇത് എങ്ങനെ പ്രയോജനപ്പെടുത്താം എന്ന് നോക്കാം. നിങ്ങളുടെ ഡിസൈനുകൾ എഐ വഴി ചെയ്യാറുണ്ടോ?',
 cap_en='Check out how AI is transforming graphic design. Learn how agencies in Kerala can benefit from this. Do you use AI for your designs?',
 cap_mg='Graphics designing-il AI konduvarunna mattangal sradheyamannu. Keralathile agencies-inu ithu engane prayojanappedutham ennu nokkam. Ningalude designs AI vazhi cheyyarundo?')

duo('acd067', 'shop_owner', 'B', 'teashop', 'ഷോപ്പ് കണ്ടന്റ് എഐ വഴി \nചെയ്യാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ കടയുടെ പരസ്യങ്ങൾ എഐ വഴി ചെയ്യണം എന്ന് വിചാരിക്കുന്നു, ഇത് നല്ലതാണോ?'), ('V', 'V', 'അനൂ, നല്ലതാണ്, കുറഞ്ഞ സമയത്തിനുള്ളിൽ കൂടുതൽ ഐഡിയകൾ എഐ നൽകും.'), ('A', 'A', 'പക്ഷേ ഇത് നാട്ടിലെ ആളുകൾക്ക് മനസ്സിലാകുന്ന രീതിയിൽ കിട്ടുമോ?'), ('V', 'wide', 'അതിനായി നിങ്ങൾ നൽകുന്ന നിർദ്ദേശങ്ങൾ മലയാളത്തിലോ ലളിതമായ ഇംഗ്ലീഷിലോ നൽകണം.'), ('V', 'V', 'ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് കണ്ടന്റ് ഉണ്ടാക്കാൻ ഇത് വലിയ സഹായമാണ്.'), ('A', 'wide', 'അത് ശരിയാണ്, ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന എന്റെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['aic'][0], theme='crm',
 cap_ml='പുതിയ കട തുടങ്ങുന്നവർക്ക് കണ്ടന്റ് തയ്യാറാക്കാൻ എഐ വലിയൊരു സഹായമാണ്. നിങ്ങളുടെ ബിസിനസ് ഐഡിയകൾ എഐ വഴി പ്ലാൻ ചെയ്യാം. ഈ വീഡിയോ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='AI is a great help for those starting new shops to create content. Plan your business ideas with AI. Send this video to a friend starting a business.',
 cap_mg='Puthiya kada thudangunnavarkku content thayyarakkan AI valiyoru sahayamanu. Ningalude business ideas AI vazhi plan cheyyam. Ee video puthiya business thudangunna suhruthinu ayachu kodukkyu.')
