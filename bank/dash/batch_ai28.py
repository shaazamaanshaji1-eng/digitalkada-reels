# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbt140', 'trader', 'B', 'shop', '5 നമ്പറുകൾ:\nഓണർ ദിവസവും നോക്കേണ്ടത്', [('A', 'wide', 'സുരേഷേ, ബിസിനസ്സിൽ ഒരു ഓണർ ദിവസവും ശ്രദ്ധിക്കേണ്ട പ്രധാന കണക്കുകൾ ഏതെല്ലാമാണ്?'), ('V', 'V', 'ബിനൂ, അഞ്ച് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം: ടോട്ടൽ സെയിൽസ്, എൻക്വയറികൾ, സ്റ്റോക്ക് ലെവൽ, സ്റ്റാഫ് പെർഫോമൻസ്, പിന്നെ ലാഭം.'), ('A', 'A', 'ഇതെല്ലാം ഓരോ ദിവസവും മാനുവൽ ആയി നോക്കാൻ നടക്കുമോ?'), ('V', 'wide', 'അതിനാണ് ഓട്ടോമേറ്റഡ് ഡാഷ്ബോർഡുകൾ ഉപയോഗിക്കുന്നത്, വിവരങ്ങൾ തനിയെ അപ്ഡേറ്റ് ആകും.'), ('V', 'V', 'ഡാറ്റ എവിടെ നിന്ന് വരുന്നു എന്നതിനനുസരിച്ചാണ് ഇത് തയ്യാറാക്കുന്ന രീതി മാറുന്നത്.'), ('A', 'wide', 'ശരിയാണ്, ഈ അഞ്ച് കണക്കുകൾ അറിഞ്ഞാൽ തന്നെ ബിസിനസ് കൃത്യമായി കൊണ്ടുപോകാം.')],
 'ഡാറ്റ നോക്കി\nബിസിനസ് വളർത്താം', topics.CTAS['dash'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിലെ പ്രധാന 5 കണക്കുകൾ ദിവസവും പരിശോധിക്കുന്നത് വഴി കൃത്യമായ പ്ലാനിംഗ് നടത്താം. ഡാഷ്ബോർഡുകൾ ഇതിന് നിങ്ങളെ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്കായി ബന്ധപ്പെടൂ.',
 cap_en='Monitoring 5 key business metrics daily helps in better planning. Digital dashboards make this process automatic and easy. Reach out for more info.',
 cap_mg='Business-ile pradhana 5 numbers daily check cheyyunnath vazhi nalla planning nadathaam. Dashboards ithinu sahayikkum. Kooduthal ariyan message cheyyoo.')

duo('dbd141', 'restaurant', 'A', 'cafe', 'ഏത് ഫുഡ് ആണ്\nകൂടുതൽ വിൽക്കുന്നത്?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ഏത് ഐറ്റമാണ് ആളുകൾക്ക് കൂടുതൽ ഇഷ്ടമെന്ന് കൃത്യമായി അറിയാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, തീർച്ചയായും, സെയിൽസ് ഡാറ്റ ഉപയോഗിച്ച് ഒരു ഡാഷ്ബോർഡ് ചെയ്താൽ ഏറ്റവും കൂടുതൽ വിറ്റ വിഭവം കണ്ടെത്താം.'), ('A', 'A', 'ഇത് അറിയുന്നത് കൊണ്ട് ബിസിനസ്സിന് എന്ത് ഗുണമാണ് ഉള്ളത്?'), ('V', 'wide', 'ഡിമാൻഡ് ഉള്ള ഐറ്റങ്ങൾ കൂടുതൽ സ്റ്റോക്ക് ചെയ്യാനും മെനുവിൽ മാറ്റങ്ങൾ വരുത്താനും സാധിക്കും.'), ('V', 'V', 'ഓരോ മാസത്തെയും ട്രെൻഡ് നോക്കി സ്പെഷ്യൽ ഓഫറുകൾ പ്ലാൻ ചെയ്യാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് നല്ലൊരു ഐഡിയ ആണല്ലോ, വെറുതെ ഗസ്സ് ചെയ്യുന്നതിനേക്കാൾ നല്ലത് ഇതാണ്.')],
 'വിൽപ്പന കൂടാൻ\nഡാറ്റ നോക്കൂ', topics.CTAS['dash'][0], theme='new',
 cap_ml='റസ്റ്റോറന്റുകളിൽ ഏറ്റവും കൂടുതൽ വിറ്റഴിക്കപ്പെടുന്ന വിഭവങ്ങൾ കണ്ടെത്തി മെനു പ്ലാൻ ചെയ്യാൻ ഡിജിറ്റൽ ഡാഷ്ബോർഡുകൾ സഹായിക്കുന്നു. ബിസിനസ് വളർത്താൻ ഡാറ്റ ഉപയോഗിക്കൂ. സംശയങ്ങൾ ചോദിക്കാം.',
 cap_en='Identify your best-selling dishes and plan your menu effectively using digital dashboards for restaurants. Use data to grow your business. Ask your doubts.',
 cap_mg='Restaurant-il kooduthal vilpanulla food ethennu thirichariyan dashboard sahayikkum. Data upayogichu business valartham. Message cheyyoo.')

duo('dbd142', 'sales_team', 'B', 'office', 'സെയിൽസ് ടീമിനെ\nഎങ്ങനെ വിലയിരുത്താം?', [('A', 'wide', 'രാഹുലേ, എന്റെ സെയിൽസ് ടീം ഓരോ ദിവസവും എത്ര എൻക്വയറി ക്ലോസ് ചെയ്യുന്നുണ്ടെന്ന് എനിക്ക് അറിയണം.'), ('V', 'V', 'നേഹേ, ഓരോ സ്റ്റാഫിന്റെയും പ്രകടനം കാണിക്കുന്ന ഒരു ഡാഷ്ബോർഡ് ഇതിന് പരിഹാരമാണ്.'), ('A', 'A', 'അതിന് ഓരോരുത്തരും ചെയ്യുന്ന കാര്യങ്ങൾ നോട്ട് ചെയ്ത് വെക്കണോ?'), ('V', 'wide', 'വേണ്ട, അവർ സിസ്റ്റത്തിൽ എന്റർ ചെയ്യുന്ന വിവരങ്ങൾ തനിയെ ഡാഷ്ബോർഡിൽ റിപ്പോർട്ട് ആയി വരും.'), ('V', 'V', 'ആരാണ് കൂടുതൽ റിസൾട്ട് ഉണ്ടാക്കുന്നത് എന്ന് ഇതിലൂടെ കൃത്യമായി മനസ്സിലാക്കാം.'), ('A', 'wide', 'എങ്കിൽ പിന്നെ പ്രകടനം നോക്കി അവർക്ക് പ്രോത്സാഹനം നൽകാൻ എളുപ്പമാകും.')],
 'ടീമിന്റെ പ്രകടനം\nകൃത്യമായി അറിയാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിന്റെ ഓരോ ദിവസത്തെയും പ്രകടനം വിലയിരുത്താൻ ഡിജിറ്റൽ ഡാഷ്ബോർഡുകൾ മികച്ച വഴിയാണ്. ബിസിനസ് സുതാര്യമാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Monitor your sales team's daily performance accurately with digital dashboards. Bring transparency to your business operations. Message us to learn more.",
 cap_mg='Sales team-inte performance daily evaluate cheyyan dashboard nallathaan. Business transparent aakkan ithu sahayikkum. Kooduthal ariyan message cheyyoo.')
