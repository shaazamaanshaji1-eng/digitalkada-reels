# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd288', 'spices_export', 'A', 'office', 'പേയ്മെന്റ് ഗേറ്റ്Âവേ എന്നാൽ എന്താണ്?\nഎങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സ്\u200cപൈസസ് വിൽക്കാൻ ഓൺലൈൻ കട തുടങ്ങുമ്പോൾ ഈ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വേണോ?'), ('V', 'V', 'നേഹേ, വേണം. കസ്റ്റമർ കാർഡ് വഴിയോ യുപിഐ വഴിയോ പണമടയ്ക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'A', 'അപ്പോൾ ആ പണം നേരിട്ട് നമ്മുടെ അക്കൗണ്ടിലേക്ക് വരുമോ?'), ('V', 'wide', 'വരും. ഓരോ ഇടപാടിനും അവർ ഒരു ചെറിയ വിഹിതം എടുക്കും. അത് ഓരോരുത്തർക്കും മാറും.'), ('V', 'V', 'തുടങ്ങുന്നതിന് മുൻപ് കെവൈസി രേഖകൾ നൽകി അക്കൗണ്ട് ശരിയാക്കണം.'), ('A', 'wide', 'അപ്പോൾ ഇത് ഓരോ പ്രോജക്റ്റിനും അനുസരിച്ചാണല്ലേ തീരുമാനിക്കുന്നത്. ശരി നോക്കാം.')],
 'സുരക്ഷിതമായ പണമിടപാടിന്\nപേയ്മെന്റ് ഗേറ്റ്\u200cവേ വേണം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഓൺലൈൻ ബിസിനസ്സിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് അറിയാമോ? പണം സുരക്ഷിതമായി അക്കൗണ്ടിലെത്താൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Do you know how a payment gateway works for your online business? It helps in receiving payments securely. Message us to learn more.',
 cap_mg='Ningalude online businessil payment gateway engane pravarthikkunnu ennariyamo? Panam suksithamayi accountilethan ithu sahayikkum. Kooduthal ariyan message cheyyu.')

duo('spd289', 'boutique', 'B', 'shop', 'വെബ്സൈറ്റ് ഡൊമൈൻ സ്വന്തം പേരിൽ\nവാങ്ങാൻ ശ്രദ്ധിക്കുമല്ലോ?', [('A', 'wide', 'സുരേഷേ, ബൂട്ടീക്കിന് വേണ്ടി വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ ഡൊമൈൻ ഡെവലപ്പർ വാങ്ങിയാൽ പോരേ?'), ('V', 'V', 'ബിനൂ, അങ്ങനെ ചെയ്യരുത്. നിങ്ങളുടെ കടയുടെ പേര് നിങ്ങളുടെ ഇമെയിൽ ഐഡിയിൽ തന്നെ വാങ്ങണം.'), ('A', 'A', 'അതെന്താ? അവർ വാങ്ങി തരുന്നതല്ലേ എളുപ്പം?'), ('V', 'wide', 'അല്ല. പിന്നീട് സൈറ്റ് മാറ്റാനോ പുതുക്കാനോ ബുദ്ധിമുട്ടാകും. നിങ്ങളുടെ നിയന്ത്രണം പോകരുത്.'), ('V', 'V', 'ഡൊമൈനും ഹോസ്റ്റിംഗും എപ്പോഴും ബിസിനസ് ഉടമയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('A', 'wide', 'അത് ശരിയാണ്. ഇനി മുതൽ അത് ഞാൻ തന്നെ ശ്രദ്ധിക്കാം.')],
 'നിങ്ങളുടെ ഡൊമൈൻ\nനിങ്ങളുടെ നിയന്ത്രണത്തിൽ', topics.CTAS['shop'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഡൊമൈൻ പേര് സ്വന്തം പേരിൽ തന്നെ വാങ്ങാൻ ശ്രദ്ധിക്കണം. ഇത് പിന്നീട് ഉണ്ടായേക്കാവുന്ന ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും. ഈ വിവരം മറ്റുള്ളവർക്കും ഷെയർ ചെയ്യൂ.',
 cap_en='Make sure to buy the domain name in your own name when starting a website. This avoids future issues. Share this with others.',
 cap_mg='Website thudangumbol domain peru swantham peril thanne vangan sradhikkanam. Ithu pinnidu undayekkavunna budhimuttukal ozhivakkum. Ee vivaram share cheyyu.')

duo('spd291', 'nri_seller', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്\nമാനേജ് ചെയ്യാമോ?', [('A', 'wide', 'ആസിഫേ, എനിക്ക് ഗൾഫിലിരുന്ന് നാട്ടിലെ ഓൺലൈൻ ഷോപ്പ് നോക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, പറ്റും. പക്ഷെ ഓർഡറുകൾ ദിവസവും ആര് പാക്ക് ചെയ്യും എന്നത് പ്രധാനമാണ്.'), ('A', 'A', 'സ്റ്റോക്ക് നോക്കാനും മറ്റും ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'wide', 'ഇല്ല. ഒരു നല്ല ഓൺലൈൻ സിസ്റ്റം ഉണ്ടെങ്കിൽ സ്റ്റോക്കും പണമിടപാടും അവിടെ ഇരുന്ന് കാണാം.'), ('V', 'V', 'നാട്ടിൽ സാധനങ്ങൾ അയക്കാൻ ഒരാളെ കൂടി ഏർപ്പാടാക്കിയാൽ മതി.'), ('A', 'wide', 'അപ്പോൾ സിസ്റ്റം ഉണ്ടെങ്കിൽ എവിടുന്നും ബിസിനസ് നോക്കാം അല്ലേ. കൊള്ളാം!')],
 'ദൂരമിരുന്നും ബിസിനസ്\nനിയന്ത്രിക്കാം', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് നിയന്ത്രിക്കാൻ ആഗ്രഹമുണ്ടോ? ഒരു ഓൺലൈൻ സ്റ്റോർ വഴി നിങ്ങൾക്ക് എളുപ്പത്തിൽ ഇത് സാധിക്കും. നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to manage your business in Kerala from the Gulf? An online store makes it easy for you. Send this to someone planning a business back home.',
 cap_mg='Gulfilirunnu nattile business niyanthrikkan agrahundo? Oru online store vazhi ningalkku ithu sadhikkum. Nattil business thudangan agrahikkunnavarkku ayachu kodukkoo.')

duo('spd292', 'home_baker', 'A', 'home', 'ഇൻസ്റ്റഗ്രാം ഉണ്ടല്ലോ, പിന്നെ\nഎന്തിനാണ് വെബ്സൈറ്റ്?', [('A', 'wide', 'അരുണേ, ഞാൻ ഇൻസ്റ്റഗ്രാമിൽ കേക്ക് ഓർഡർ എടുക്കുന്നുണ്ട്. പിന്നെ എന്തിനാ വെബ്സൈറ്റ്?'), ('V', 'V', 'സ്നേഹേ, ഇൻസ്റ്റഗ്രാമിൽ നമുക്ക് പരിമിതികളുണ്ട്. വെബ്സൈറ്റ് ആകുമ്പോൾ അത് നിങ്ങളുടെ സ്വന്തം ബ്രാൻഡാണ്.'), ('A', 'A', 'ഓർഡർ എടുക്കുന്നത് എളുപ്പമാകുമോ?'), ('V', 'wide', 'തീർച്ചയായും. പേയ്മെന്റും അഡ്രസ്സും എല്ലാം ഒരിടത്ത് കിട്ടും. മെസ്സേജ് അയച്ചു ബുദ്ധിമുട്ടേണ്ട.'), ('V', 'V', 'കൂടാതെ നിങ്ങളുടെ കസ്റ്റമർ ഡാറ്റയും എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ തന്നെ ഉണ്ടാകും.'), ('A', 'wide', 'അത് ശരിയാണ്. അപ്പോൾ വെബ്സൈറ്റ് കൂടുതൽ വിശ്വാസ്യത നൽകും.')],
 'സ്വന്തം വെബ്സൈറ്റ്\nകൂടുതൽ വിശ്വാസ്യത', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് ഉള്ളവർക്ക് വെബ്സൈറ്റ് ആവശ്യമാണോ? നിങ്ങളുടെ ബിസിനസ് വളർത്താൻ ഒരു വെബ്സൈറ്റ് എങ്ങനെ സഹായിക്കും എന്ന് നോക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Do Instagram page owners need a website? Let's see how a website helps in growing your business. Message for more details.",
 cap_mg='Instagram page ullavarkku website avashyamano? Ningalude business valarthan oru website engane sahayikkum ennu nokkam. Kooduthal vivarangalkku message cheyyu.')
