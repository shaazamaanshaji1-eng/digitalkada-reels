# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd074', 'owner_abroad', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്\nകൈപ്പിടിയിലാക്കാൻ കഴിയുമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ കടയിലെ വിൽപന വിവരം അറിയാൻ എപ്പോഴും സ്റ്റാഫിനെ വിളിക്കേണ്ടി വരുന്നു.'), ('V', 'V', 'ഷഹാനേ, അതിന്റെ ആവശ്യമില്ല, ഒരു ഡാഷ്ബോർഡ് ഉണ്ടെങ്കിൽ ഫോണിൽ തന്നെ എല്ലാം കാണാം.'), ('A', 'A', 'ഗൾഫിലിരുന്ന് ഓരോ ദിവസത്തെയും കൃത്യമായ കണക്ക് തത്സമയം കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഇൻവെന്ററി സോഫ്റ്റ്\u200cവെയറുമായി ബന്ധിപ്പിച്ചാൽ സെയിൽസ് വിവരങ്ങൾ നേരിട്ട് വരും.'), ('V', 'V', 'ഡാറ്റ വരുന്നത് എവിടെ നിന്നാണെന്നും അത് എത്ര തവണ പുതുക്കണമെന്നും ആദ്യം തീരുമാനിക്കണം.'), ('A', 'wide', 'എങ്കിൽ ഓരോ കാര്യത്തിനും സ്റ്റാഫിനെ വിളിച്ചു ബുദ്ധിമുട്ടിക്കേണ്ടി വരില്ലല്ലോ.')],
 'ബിസിനസ് വിവരങ്ങൾ\nവിരൽത്തുമ്പിൽ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='കേരളത്തിലെ നിങ്ങളുടെ ബിസിനസ് വിവരങ്ങൾ ലോകത്തിന്റെ എവിടെയിരുന്നും തത്സമയം നിരീക്ഷിക്കാം. ഡാഷ്ബോർഡ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഡാറ്റ എവിടെ നിന്നാണ് വരുന്നതെന്ന് കൃത്യമായി മനസ്സിലാക്കുക. നിങ്ങളുടെ ബിസിനസ് ഡിജിറ്റൽ ആക്കാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Monitor your business in Kerala from anywhere in the world. Understand where your data comes from before building a dashboard. Want to digitize your business?',
 cap_mg='Nattile business details lokathinte evide irunnum thalsamayam kaanaam. Dashboard nirmathine munpu data source manassilaakkuka. Business digital aakkan aagrahamaano?')

duo('dbd075', 'multi_branch', 'B', 'office', 'പല സ്ഥലത്തെ ബ്രാഞ്ച് കണക്കുകൾ\nഒറ്റ സ്ക്രീനിൽ കാണാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ അഞ്ച് ബ്രാഞ്ചിലെയും വിൽപന വിവരങ്ങൾ ഓരോന്നായി നോക്കാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നേഹേ, എല്ലാ ബ്രാഞ്ചിലെയും വിവരങ്ങൾ ഒരുമിച്ച് കാണാൻ ഒരു സെൻട്രൽ ഡാഷ്ബോർഡ് മതി.'), ('A', 'A', 'ഇത് ചെയ്യാൻ വലിയ സാങ്കേതിക വിദ്യകൾ വേണോ?'), ('V', 'wide', 'നിങ്ങൾ നിലവിൽ ഉപയോഗിക്കുന്ന ബില്ലിംഗ് സിസ്റ്റത്തിൽ നിന്ന് ഡാറ്റ എടുക്കാൻ കഴിയണം.'), ('V', 'V', 'ഓരോ ബ്രാഞ്ചിലെയും സ്റ്റോക്കും വിൽപനയും ഒരേ സ്ക്രീനിൽ കാണാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ ഏത് ബ്രാഞ്ചിലാണ് കൂടുതൽ ശ്രദ്ധ വേണ്ടതെന്ന് പെട്ടെന്ന് അറിയാം.')],
 'എല്ലാ ബ്രാഞ്ചും\nഒറ്റ സ്ക്രീനിൽ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='മൾട്ടി ബ്രാഞ്ച് ബിസിനസുകൾക്ക് ഓരോ സ്ഥലത്തെയും കണക്കുകൾ ഒരുമിച്ച് കാണാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറുമായി ഇത് എങ്ങനെ ബന്ധിപ്പിക്കാം എന്ന് ചോദിച്ചറിയൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടുക.',
 cap_en='Dashboards help multi-branch businesses see all data in one place. Learn how to connect this with your billing software. Contact for more details.',
 cap_mg='Multi branch businessukalkku ellam oridathu kaanan dashboard sahayikkum. Billing software-umayi ithu engane bandhippikkaam ennariyuka. Kooduthal vivarangalkkayi bandhappaduka.')

duo('dbd077', 'restaurant', 'A', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് വിഭവമാണ്\nകൂടുതൽ ലാഭം തരുന്നതെന്ന് അറിയാമോ?', [('A', 'wide', 'റോഷാ, കൂടുതൽ ഓർഡർ വരുന്നത് ചിക്കൻ വിഭവങ്ങൾക്കാണോ അതോ മട്ടൻ വിഭവങ്ങൾക്കാണോ?'), ('V', 'V', 'ആൽവിനേ, അത് ഊഹിക്കാതെ ഡാഷ്ബോർഡിലെ ചാർട്ട് നോക്കിയാൽ കൃത്യമായി അറിയാം.'), ('A', 'A', 'ലാഭത്തിന്റെ അടിസ്ഥാനത്തിൽ ഇത് തരംതിരിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഏറ്റവും കൂടുതൽ വിറ്റതും ഏറ്റവും ലാഭം തന്നതും വേർതിരിച്ചു കാണാം.'), ('V', 'V', 'ഇത് മനസ്സിലാക്കിയാൽ അടുത്ത മാസത്തെ സ്റ്റോക്ക് എടുക്കുന്നത് എളുപ്പമാകും.'), ('A', 'wide', 'ഇതറിഞ്ഞാൽ മോശം വിഭവങ്ങൾ മെനുവിൽ നിന്ന് മാറ്റുകയും ചെയ്യാമല്ലോ.')],
 'ലാഭകരമായ വിഭവങ്ങൾ\nതിരിച്ചറിയാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='റസ്റ്റോറന്റ് ബിസിനസ്സിൽ ഏത് വിഭവമാണ് നിങ്ങൾക്ക് കൂടുതൽ ലാഭം നൽകുന്നതെന്ന് ഡാറ്റ ഉപയോഗിച്ച് കണ്ടെത്താം. ഊഹങ്ങൾക്ക് പകരം കൃത്യമായ കണക്കുകൾ ഉപയോഗിച്ച് തീരുമാനങ്ങൾ എടുക്കൂ. നിങ്ങളുടെ മെനു ലാഭകരമാണോ?',
 cap_en='Find out which dish gives you more profit in your restaurant using data. Make decisions based on facts, not guesses. Is your menu profitable?',
 cap_mg='Restaurant businessil ethu vibhavamaanu kooduthal laabham tharunnath ennariyuka. Oohangalkku pakaram kanakkukal upayogikkuka. Ningalude menu profitable aano?')

duo('dbd078', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീമിന്റെ പ്രകടനം\nഒറ്റ നോട്ടത്തിൽ വിലയിരുത്തണോ?', [('A', 'wide', 'രാഹുലേ, ഓരോ സെയിൽസ് പേഴ്സണും എത്ര ഓർഡർ കൊണ്ടുവരുന്നു എന്ന് അറിയാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, അതിനായി ഒരു പെർഫോമൻസ് ഡാഷ്ബോർഡ് സെറ്റ് ചെയ്താൽ മതി.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ വിവരങ്ങളാണ് ഉണ്ടാവുക?'), ('V', 'wide', 'ഓരോരുത്തരും നടത്തിയ കോളുകൾ, മീറ്റിംഗുകൾ, കിട്ടിയ ഓർഡറുകൾ എന്നിവ കാണാം.'), ('V', 'V', 'ടീമിലെ ഓരോരുത്തരുടെയും പുരോഗതി ഇതിലൂടെ തത്സമയം ട്രാക്ക് ചെയ്യാം.'), ('A', 'wide', 'ടീമിനെ കൃത്യമായി നയിക്കാൻ ഇത് വലിയ സഹായമാകും.')],
 'ടീം പ്രകടനം\nകൃത്യമായി അളക്കാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീമിനെ കൂടുതൽ കാര്യക്ഷമമാക്കാൻ ഒരു പെർഫോമൻസ് ഡാഷ്ബോർഡ് സഹായിക്കും. ഡാറ്റ നോക്കി ടീമിന് കൃത്യമായ നിർദ്ദേശങ്ങൾ നൽകാം. നിങ്ങളുടെ സെയിൽസ് ടീം എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?',
 cap_en='A performance dashboard helps make your sales team more efficient. Give instructions based on real data. How is your sales team performing?',
 cap_mg='Ningalude sales teamine kooduthal karyakshamamaakkan dashboard sahayikkum. Data nokki nirdheshangal nalkuka. Sales team engane pravarthikkunnu?')

duo('dbd079', 'trader', 'A', 'teashop', 'സ്റ്റോക്ക് തീരുന്നത് മുൻകൂട്ടി\nഅറിയാൻ സംവിധാനമുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, സാധനങ്ങൾ തീരുമ്പോൾ മാത്രം അറിയുന്നത് ബിസിനസിനെ ബാധിക്കുന്നുണ്ട്.'), ('V', 'V', 'അനൂ, ഡാഷ്ബോർഡിൽ ലോ സ്റ്റോക്ക് അലേർട്ട് വെച്ചാൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.'), ('A', 'A', 'ഇതൊരു പ്രത്യേക ആപ്പിൽ മാത്രമാണോ കാണാൻ പറ്റുക?'), ('V', 'wide', 'അല്ല, നിങ്ങളുടെ നിലവിലെ ഡാറ്റ ഉപയോഗിച്ച് വെബ് ബ്രൗസറിലും കാണാം.'), ('V', 'V', 'ഏതൊക്കെ സാധനങ്ങളാണ് സ്റ്റോക്ക് കുറവെന്ന് ചുവന്ന നിറത്തിൽ കാണിക്കാൻ സാധിക്കും.'), ('A', 'wide', 'കൊള്ളാം, സാധനങ്ങൾ തീരുന്നതിന് മുൻപ് തന്നെ ഓർഡർ ചെയ്യാമല്ലോ.')],
 'സ്റ്റോക്ക് തീരും മുൻപേ\nതയ്യാറെടുക്കാം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='സ്റ്റോക്ക് തീരുന്നത് മൂലം കസ്റ്റമേഴ്സിനെ നഷ്ടപ്പെടാതിരിക്കാൻ ഒരു ഇൻവെന്ററി ഡാഷ്ബോർഡ് സഹായിക്കും. ഡാറ്റ അപ്ഡേറ്റ് ചെയ്യുന്ന രീതി അനുസരിച്ചായിരിക്കും ഇതിന്റെ പ്രവർത്തനം. ഈ വീഡിയോ ആർക്കെങ്കിലും ഉപകാരപ്പെടുമോ?',
 cap_en='An inventory dashboard helps prevent losing customers due to out-of-stock items. Its working depends on how data is updated. Will this video help someone?',
 cap_mg='Stock theerunnathu moolam customersine nashtappedathirikkaan dashboard sahayikkum. Data update cheyyunna reethi mukhyaamanu. Ee video aarkkenkilum upakarappadumo?')

