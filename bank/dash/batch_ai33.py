# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd163', 'owner_abroad', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിലെ\nസെയിൽസ് വിവരങ്ങൾ കാണാൻ പറ്റുമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിലെ ഓരോ ദിവസത്തെയും സെയിൽസ് നോക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, ഡാഷ്ബോർഡ് വഴി നാട്ടിലെ വിവരങ്ങൾ ഫോണിൽ തന്നെ കാണാം.'), ('A', 'A', 'അത് തത്സമയം അപ്ഡേറ്റ് ആകുമോ അതോ രാത്രി നോക്കണോ?'), ('V', 'wide', 'ബില്ലിംഗ് സിസ്റ്റത്തിൽ നിന്നും വിവരങ്ങൾ ഓട്ടോമാറ്റിക് ആയി ഇതിലേക്ക് വരും.'), ('V', 'V', 'ഇൻവെന്ററി, സ്റ്റാഫ് അറ്റൻഡൻസ് എന്നിവയും ഒരു സ്ക്രീനിൽ തന്നെ സെറ്റ് ചെയ്യാം.'), ('A', 'wide', 'ശരിയാണ്, അതാകുമ്പോൾ അവിടെ പോയി നിൽക്കാതെ തന്നെ കാര്യങ്ങൾ നിയന്ത്രിക്കാം.')],
 'ബിസിനസ് വിവരങ്ങൾ\nവിരൽത്തുമ്പിൽ ലഭിക്കും', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നാട്ടിലെ ബിസിനസ് ഗൾഫിലിരുന്ന് നിയന്ത്രിക്കാം. ഡാഷ്ബോർഡ് വഴി സെയിൽസ് വിവരങ്ങൾ തത്സമയം അറിയാൻ സാധിക്കും. നിങ്ങളുടെ ബിസിനസ് സിസ്റ്റം ഇതിനായി എങ്ങനെ മാറ്റാം?',
 cap_en='Monitor your Kerala business from the Gulf. Real-time sales data is accessible via a mobile dashboard. How can you set this up for your shop?',
 cap_mg='Naattile business Gulf-il irunnu control cheyyam. Dashboard vazhi sales vivarangal thalsamayam ariyan sadhikkum. Ningalude business system ithinayi engane maattam?')

duo('dbd166', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീം എവിടെ വരെയായി?\nഫോണിൽ നോക്കി മനസ്സിലാക്കാം', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീം ഇന്ന് എത്ര പേരെ കണ്ടു എന്ന് അറിയാൻ എന്തെങ്കിലും വഴിയുണ്ടോ?'), ('V', 'V', 'നേഹേ, ടീമിന്റെ ഓരോ ദിവസത്തെയും വിസിറ്റുകളും എൻക്വയറികളും ഡാഷ്ബോർഡിൽ കാണാം.'), ('A', 'A', 'ഓരോരുത്തരും എത്ര ടാർഗെറ്റ് പൂർത്തിയാക്കി എന്ന് നോക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ഓരോ സ്റ്റാഫിന്റെയും പെർഫോമൻസ് ഗ്രാഫ് ആയി തന്നെ ഇതിൽ വരും.'), ('V', 'V', 'ഫീൽഡിൽ ഉള്ളവർ ഡാറ്റ അപ്ഡേറ്റ് ചെയ്യുന്ന മുറയ്ക്ക് നിങ്ങൾക്ക് ഇത് കാണാം.'), ('A', 'wide', 'ഇതറിയാൻ ഇനി ടീം മീറ്റിംഗിനായി കാത്തിരിക്കേണ്ടതില്ലല്ലോ.')],
 'ടീം വർക്ക്\nകൃത്യമായി വിലയിരുത്താം', topics.CTAS['dash'][0], theme='new',
 cap_ml='സെയിൽസ് ടീമിന്റെ പ്രവർത്തനം ഇനി വിരൽത്തുമ്പിൽ. ഓരോ വിസിറ്റും ടാർഗെറ്റും തത്സമയം വിലയിരുത്താൻ ഡാഷ്ബോർഡ് സഹായിക്കും. നിങ്ങളുടെ ടീമിനെ ഡിജിറ്റൽ ആക്കണോ?',
 cap_en="Track your sales team's performance instantly. Dashboards help you evaluate visits and targets in real-time. Want to digitize your team?",
 cap_mg='Sales team-inte pravarthanam ini viral-thumbil. Oro visit-um target-um thalsamayam vilayiruthaan dashboard sahayikkum. Ningalude team-ine digital aakkano?')

duo('dbd167', 'restaurant', 'A', 'cafe', 'ഏത് ഫുഡ് ആണ് കൂടുതൽ വിൽക്കുന്നത്?\nഡാഷ്ബോർഡ് പറഞ്ഞുതരും', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ഏത് വിഭവമാണ് കസ്റ്റമേഴ്സിന് കൂടുതൽ ഇഷ്ടമെന്ന് എങ്ങനെ കൃത്യമായി അറിയാം?'), ('V', 'V', 'ആൽവിനേ, നിങ്ങളുടെ സെയിൽസ് ഡാറ്റ ഉപയോഗിച്ച് ഒരു ഡാഷ്ബോർഡ് ചെയ്താൽ മതി.'), ('A', 'A', 'അതിൽ ലാഭം കൂടുതൽ തരുന്ന ഐറ്റം തിരിച്ചറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, വിൽപന കൂടിയതും എന്നാൽ ലാഭം കുറഞ്ഞതുമായ ഐറ്റങ്ങൾ വേർതിരിച്ചറിയാം.'), ('V', 'V', 'മെനുവിൽ മാറ്റം വരുത്താൻ ഈ വിവരങ്ങൾ നിങ്ങളെ സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, വെറുതെ ഊഹിക്കുന്നതിനേക്കാൾ നല്ലത് കണക്കുകൾ നോക്കുന്നതാണ്.')],
 'കൂടുതൽ ലാഭമുള്ള\nവിഭവങ്ങൾ കണ്ടെത്താം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='റസ്റ്റോറന്റിലെ സെയിൽസ് ട്രെൻഡുകൾ ഇനി കൃത്യമായി മനസ്സിലാക്കാം. ഏത് വിഭവമാണ് കൂടുതൽ ലാഭം നൽകുന്നതെന്ന് ഡാഷ്ബോർഡ് കാണിച്ചുതരും. നിങ്ങളുടെ മെനു ലാഭകരമാണോ?',
 cap_en="Understand your restaurant's sales trends accurately. A dashboard shows which dishes bring the most profit. Is your menu profitable?",
 cap_mg='Restaurant-ile sales trends ini krithyamayi manassilaakkam. Ethu vibhavamaanu kooduthal laabham nalkunnath-ennu dashboard kaanichu tharum. Ningalude menu laabhakaramaano?')

duo('dbd168', 'trader', 'A', 'shop', 'ഡാഷ്ബോർഡ് ചെയ്യാൻ\nഎത്ര പണം വേണമെന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'സുരേഷേ, എന്റെ ഷോപ്പിന് വേണ്ടി ഒരു ഡാഷ്ബോർഡ് സെറ്റ് ചെയ്യാൻ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, നിങ്ങൾ ഇപ്പോൾ ഡാറ്റ എവിടെയാണ് സൂക്ഷിക്കുന്നത് എന്നതാണ് ആദ്യത്തെ കാര്യം.'), ('A', 'A', 'എക്സൽ ഷീറ്റിലോ അതോ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിലോ ആണെങ്കിൽ മാറുമോ?'), ('V', 'wide', 'മാറും, ഡാറ്റ എവിടെ നിന്ന് എടുക്കണം എന്നതും എത്ര പേജുകൾ വേണം എന്നതും പ്രധാനമാണ്.'), ('V', 'V', 'ഓട്ടോമേഷൻ ആവശ്യമുണ്ടോ എന്നതിനനുസരിച്ചും നിർമ്മാണ രീതി മാറും.'), ('A', 'wide', 'അപ്പോൾ ഓരോ ബിസിനസ്സിനും ഇത് വ്യത്യസ്തമായിരിക്കും അല്ലേ?')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച്\nഡാഷ്ബോർഡ് പ്ലാൻ ചെയ്യാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായ ഡാഷ്ബോർഡ് എങ്ങനെ പ്ലാൻ ചെയ്യാം? ഡാറ്റാ സ്രോതസ്സും ആവശ്യങ്ങളും അനുസരിച്ചാണ് ഇതിന്റെ നിർമ്മാണം മാറുന്നത്. പ്ലാനിംഗ് തുടങ്ങാൻ തയ്യാറാണോ?',
 cap_en='How to plan the right dashboard for your business? Development depends on data sources and specific requirements. Ready to start planning?',
 cap_mg='Ningalude business-inu aniyojyamaya dashboard engane plan cheyyaam? Data source-um aavashyangalum anusarichaanu ithinte nirmanam maarunnath. Planning thudangaan thayaaraano?')
