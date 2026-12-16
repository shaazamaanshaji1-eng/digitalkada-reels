# dash: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd060', 'owner_abroad', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് കണക്കുകൾ\nഎങ്ങനെ തത്സമയം കാണാം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ കടയിലെ വിവരങ്ങൾ ദിവസവും കാണാൻ എന്താണ് വഴി?'), ('V', 'V', 'ഷഹാനേ, കടയിലെ വിവരങ്ങൾ തനിയെ ഒരു സ്ക്രീനിൽ വരുന്ന ഡാഷ്ബോർഡ് ചെയ്യാം.'), ('A', 'A', 'അതിന് വലിയ സാങ്കേതിക വിദ്യകൾ വേണ്ടിവരുമോ?'), ('V', 'wide', 'ബില്ലിംഗ് അല്ലെങ്കിൽ സോഫ്റ്റ്\u200cവെയറിലെ വിവരങ്ങൾ ഇതിലേക്ക് നേരിട്ട് ബന്ധിപ്പിക്കാം.'), ('V', 'V', 'മൊബൈൽ വഴി ലോകത്ത് എവിടെയിരുന്നും വിൽപന വിവരം തത്സമയം അറിയാൻ സാധിക്കും.'), ('A', 'wide', 'ഞാൻ നാട്ടിലെ മാനേജറോട് ഇത് ഉടൻ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'വിവരങ്ങൾ ഫോണിൽ\nബിസിനസ് കൈയ്യിൽ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ കടയിലെ വിൽപനയും കണക്കുകളും ഫോണിൽ കാണാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. വിവരങ്ങൾ കൃത്യമായി അറിയാൻ ഇത് ഉപകരിക്കും. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Track your shop sales and numbers in Kerala directly from abroad using a dashboard on your phone. Send this to a business owner abroad.',
 cap_mg='Gulf-il irunnu naattile shop-inte sales phone-il kaanaan dashboard sahaayikkum. Ee video friends-ine ayakkute?')

duo('dbd061', 'multi_branch', 'B', 'office', 'എല്ലാ ബ്രാഞ്ചിന്റെയും വിൽപന വിവരങ്ങൾ\nഒരൊറ്റ സ്ക്രീനിൽ ലഭിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, പല സ്ഥലങ്ങളിലുള്ള ബ്രാഞ്ചുകളിലെ കണക്കുകൾ ഒരുമിച്ച് കാണാൻ സാധിക്കുമോ?'), ('V', 'V', 'നേഹേ, എല്ലാ ശാഖകളിലെയും ബില്ലിംഗ് ഡാറ്റ ഒരു ഡാഷ്ബോർഡിലേക്ക് മാറ്റാൻ സാധിക്കും.'), ('A', 'A', 'ഓരോ ബ്രാഞ്ചിലെയും ആളുകളോട് ഫോണിൽ ചോദിക്കേണ്ട കാര്യമില്ലേ?'), ('V', 'wide', 'ഇല്ല, വിൽപനയും സ്റ്റോക്കും ഒറ്റ സ്ക്രീനിൽ തത്സമയം കണ്ടുപിടിക്കാം.'), ('V', 'V', 'ഏത് ബ്രാഞ്ചിലാണ് കൂടുതൽ കച്ചവടം എന്ന് പെട്ടെന്ന് മനസ്സിലാക്കാൻ ഇതിലൂടെ കഴിയും.'), ('A', 'wide', 'ഇത് വലിയ ഉപകാരമാണ്, ഞാൻ ബ്രാഞ്ച് മാനേജർമാരുമായി സംസാരിക്കാം.')],
 'എല്ലാ ശാഖകളും\nഒറ്റ സ്ക്രീനിൽ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='വ്യത്യസ്ത ബ്രാഞ്ചുകളിലെ കണക്കുകൾ ഒരിടത്ത് കാണാൻ ഡാഷ്ബോർഡ് നിർമ്മിക്കാം. നിങ്ങളുടെ ബിസിനസിന് ആവശ്യമായ സവിശേഷതകൾ എന്തൊക്കെയാണെന്ന് അറിയുക. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Consolidate daily numbers from all your business branches onto a single dashboard screen. Comment for more details.',
 cap_mg='Ella branch-inteyum kanakku oru screen-il kaanaan dashboard സഹായിക്കും. Kooduthal ariyaan comment cheyyu.')

duo('dbd062', 'sales_team', 'B', 'office', 'ഓണർ ദിവസവും പരിശോധിക്കേണ്ട\nപ്രധാന വിവരങ്ങൾ ഏതെല്ലാമാണ്?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് നടത്തുമ്പോൾ ദിവസവും പ്രധാനമായും എന്തൊക്കെ വിവരങ്ങളാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, വിൽപന, പുതിയ കസ്റ്റമർമാർ, സ്റ്റോക്ക് അവസ്ഥ എന്നിവ ദിവസവും പരിശോധിക്കണം.'), ('A', 'A', 'ഇതെല്ലാം ഓരോ റിപ്പോർട്ടായി എടുത്തു നോക്കാൻ സമയം പോവില്ലേ?'), ('V', 'wide', 'ഇതെല്ലാം പ്രധാനപ്പെട്ട 5 എണ്ണമായി ഒറ്റ ഡാഷ്ബോർഡിൽ ക്രമീകരിക്കാം.'), ('V', 'V', 'ഇത് വഴി സമയം ലാഭിക്കാനും ശരിയായ തീരുമാനങ്ങൾ വേഗത്തിൽ എടുക്കാനും സാധിക്കും.'), ('A', 'wide', 'ഞാൻ എന്റെ ടീമിനോട് ഈ വിവരങ്ങൾ ക്രമീകരിക്കാൻ പറയാം.')],
 'പ്രധാന കണക്കുകൾ\nകൃത്യമായ തീരുമാനങ്ങൾ', topics.CTAS['dash'][0], theme='new',
 cap_ml='ഒരു സ്ഥാപന ഉടമ ദിവസവും അറിയേണ്ട പ്രധാന കണക്കുകൾ ഒരു സ്ക്രീനിൽ കൊണ്ടുവരാം. ഇത് നിങ്ങളുടെ ബിസിനസ് കാര്യക്ഷമമാക്കും. അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Keep track of your top daily business numbers on a unified dashboard. Share your thoughts in the comments.',
 cap_mg='Daily owner nokkenda main numbers oru screen-il kaanaan ഡാഷ്ബോർഡ് സഹായിക്കും. Comment ചെയ്യൂ.')

duo('dbd063', 'restaurant', 'A', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് ഭക്ഷണമാണ്\nകൂടുതൽ വിൽക്കുന്നതെന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ദിവസവും കൂടുതൽ വിറ്റഴിയുന്ന വിഭവങ്ങൾ എങ്ങനെ കണ്ടെത്താം?'), ('V', 'V', 'ആൽവിനേ, പോസ് സോഫ്റ്റ്\u200cവെയറിലെ വിൽപന വിവരങ്ങൾ ഒരു ഡാഷ്ബോർഡിലേക്ക് മാറ്റാം.'), ('A', 'A', 'അത് വഴി എന്ത് മാറ്റമാണ് ഉണ്ടാകുന്നത്?'), ('V', 'wide', 'കൂടുതൽ ആവശ്യക്കാരുള്ള വിഭവങ്ങൾ കണ്ടെത്തി ആവശ്യത്തിന് സാധനങ്ങൾ കരുതാം.'), ('V', 'V', 'നഷ്ടം ഒഴിവാക്കാനും വിൽപന കൂട്ടാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ബില്ലിംഗ് സിസ്റ്റം പരിശോധിക്കാം.')],
 'കൃത്യമായ വിൽപന\nകുറഞ്ഞ നഷ്ടം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='റസ്റ്റോറന്റുകളിലെ ഏറ്റവും കൂടുതൽ വിറ്റഴിക്കപ്പെടുന്ന വിഭവങ്ങൾ കണ്ടെത്താൻ ഡാഷ്ബോർഡ് സഹായിക്കുന്നു. നിങ്ങളുടെ ബിസിനസിന് ഇത് ആവശ്യമാണോ എന്ന് പരിശോധിക്കൂ.',
 cap_en='Identify fast-moving food items in your restaurant using a connected sales dashboard. Drop a comment to learn more.',
 cap_mg='Restaurant-il eethu item kooduthal vilkkunnundennu dashboard vazhi ariyaam. Comment ചെയ്യൂ.')

duo('dbd064', 'trader', 'A', 'shop', 'സ്റ്റോക്ക് തീരുന്നത് മുൻകൂട്ടി\nമനസ്സിലാക്കാൻ സാധിക്കുമോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ സാധനങ്ങൾ തീരാൻ പോകുന്നത് എങ്ങനെ നേരത്തെ അറിയാം?'), ('V', 'V', 'ബിനൂ, സ്റ്റോക്ക് വിവരങ്ങൾ അറിയാൻ പ്രത്യേക ഡാഷ്ബോർഡ് മുന്നറിയിപ്പുകൾ സഹായിക്കും.'), ('A', 'A', 'ഓരോ ഐറ്റവും പ്രത്യേകം എടുത്ത് പരിശോധിക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'ഇല്ല, കുറവുള്ള സാധനങ്ങൾ ചുവപ്പ് നിറത്തിൽ സ്ക്രീനിൽ തനിയെ കാണിക്കും.'), ('V', 'V', 'അതിനാൽ ആവശ്യമായ സാധനങ്ങൾ കൃത്യസമയത്ത് ഓർഡർ ചെയ്യാൻ സാധിക്കും.'), ('A', 'wide', 'ഇത് വളരെ നല്ല ആശയമാണ്, ഞാൻ സ്റ്റോക്ക് പരിശോധിക്കാം.')],
 'കൃത്യമായ സ്റ്റോക്ക്\nമുടങ്ങാത്ത വിൽപന', topics.CTAS['dash'][0], theme='faq',
 cap_ml='കടകളിൽ സ്റ്റോക്ക് തീരുന്നത് മുൻകൂട്ടി അറിയാൻ ഡാഷ്ബോർഡുകൾ ഉപയോഗിക്കാം. ഇത് വഴി കച്ചവടം തടസ്സമില്ലാതെ മുന്നോട്ട് കൊണ്ടുപോകാം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Get automatic alerts before your stock runs out with a customized inventory dashboard. Comment for details.',
 cap_mg='Stock theerunnathinu munpe ariyaan dashboard sahaayikkum. Kooduthal ariyan comment cheyyu.')

duo('dbd065', 'owner_abroad', 'A', 'home', 'നാട്ടിലെ ബിസിനസ് വിൽപന ഫോണിൽ\nനേരിട്ട് കാണാൻ സംവിധാനമുണ്ടോ?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ നടക്കുന്ന വിൽപന വിവരങ്ങൾ ദിവസവും ഫോണിൽ കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, കടയിലെ വിവരങ്ങൾ മൊബൈൽ ഡാഷ്ബോർഡ് വഴി എവിടെയിരുന്നും കാണാം.'), ('A', 'A', 'ഇതിന് എല്ലാ ദിവസവും മാനേജർ കണക്കുകൾ അയച്ചു തരേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ബില്ലിംഗ് മെഷീനിൽ നിന്ന് ഡാറ്റ തനിയെ ഇതിലേക്ക് അപ്\u200cഡേറ്റ് ആകും.'), ('V', 'V', 'ഇത് വഴി കണക്കുകളിലെ തെറ്റുകൾ ഒഴിവാക്കാനും സുതാര്യത ഉറപ്പാക്കാനും സാധിക്കും.'), ('A', 'wide', 'നാട്ടിൽ പുതിയ കട തുടങ്ങുന്ന എന്റെ സഹോദരന് ഇത് പറഞ്ഞുകൊടുക്കാം.')],
 'ഗൾഫിലുള്ള സഹോദരന്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് നടത്തുന്ന പ്രവാസികൾക്ക് വിൽപന വിവരങ്ങൾ തത്സമയം ഫോണിൽ കാണാം. ഗൾഫിലുള്ള പ്രവാസി സുഹൃത്തുക്കൾക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en="Monitor your shop's performance directly on your mobile phone from anywhere in the world. Send this video to a friend in the Gulf.",
 cap_mg='Naattile business sales phone-il tatsuamayam kaanam. Gulf-il ulla ninkalute friends-ine ee video ayakkute?')

duo('dbt066', 'multi_branch', 'A', 'office', '3 കാര്യം: ഡാഷ്ബോർഡ് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ബിസിനസിന് ഡാഷ്ബോർഡ് ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ഒന്നാമതായി, പ്രധാനപ്പെട്ട വിവരങ്ങൾ മാത്രം സ്ക്രീനിൽ കാണിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ടാമതായി, നിലവിലുള്ള സോഫ്റ്റ്\u200cവെയറുമായി ഇത് ബന്ധിപ്പിക്കാൻ കഴിയണം.'), ('V', 'V', 'മൂന്നാമതായി, മൊബൈലിലും കമ്പ്യൂട്ടറിലും ഒരുപോലെ വ്യക്തമായി കാണാൻ സാധിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെച്ച് ഞാൻ പുതിയ ഡാഷ്ബോർഡ് ആസൂത്രണം ചെയ്യാം.')],
 'ലളിതമായ ഡാഷ്ബോർഡ്\nവ്യക്തമായ കണക്കുകൾ', topics.CTAS['dash'][0], theme='tip',
 cap_ml='ബിസിനസ് ഡാഷ്ബോർഡുകൾ നിർമ്മിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന 3 കാര്യങ്ങൾ ഇവയാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ.',
 cap_en='Here are 3 key points to consider when creating a business dashboard for your enterprise. Let us know your thoughts in the comments.',
 cap_mg='Dashboard tayaraakkumpol sradhikkenda 3 karyangal ivayaanu. Doubt undo? Comment cheyyu.')

