# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd060', 'boutique', 'B', 'shop', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എന്നാൽ\nശരിക്കും എന്താണ്?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ സൈറ്റിൽ നിന്ന് ഡ്രസ്സ് എടുക്കുമ്പോൾ കാർഡ് വഴിയൊക്കെ പണമടയ്ക്കുന്ന സംവിധാനമാണോ?'), ('V', 'V', 'ബിനൂ, അതെ, യുപിഐ വഴിയോ കാർഡ് വഴിയോ പണം സ്വീകരിക്കാൻ ഇത് സഹായിക്കുന്നു.'), ('A', 'A', 'ഓരോ ഇടപാടിനും ഇവർ ചെറിയ തുക ഈടാക്കും, കെവൈസി രേഖകളും നൽകണം.'), ('V', 'wide', 'സുരക്ഷിതമായി പണം നമ്മുടെ ബാങ്ക് അക്കൗണ്ടിൽ എത്താൻ ഇത് നിർബന്ധമാണ്.')],
 'സുരക്ഷിതമായ പണമിടപാട്\nഇനി എളുപ്പമാക്കാം', topics.CTAS['shop'][0], theme='new',
 cap_ml='കേരളത്തിലെ ബിസിനസ്സുകാർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേയെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ വെബ്സൈറ്റിൽ ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു? കൂടുതൽ അറിയാൻ താഴെ വായിക്കൂ.',
 cap_en='Everything Kerala business owners need to know about payment gateways. How does it work on your website? Read more to find out.',
 cap_mg='Keralathile business-karu payment gateway-ye kurichu arinjirikkenda karyangal. Ningalude website-il ithu engane pravarthikkunnu? Kooduthal ariyan thazhe vayikkoo.')

duo('spd063', 'boutique', 'B', 'teashop', 'ഡെലിവറി എങ്ങനെയാണ്\nഓൺലൈൻ ഷോപ്പിൽ നടക്കുന്നത്?', [('A', 'wide', 'വിഷ്ണൂ, ഓരോ ഓർഡറും നമ്മൾ നേരിട്ട് പോയി അയക്കേണ്ടി വരുമോ?'), ('V', 'V', 'അനൂ, വേണ്ട, കൊറിയർ കമ്പനികളെ നമ്മുടെ വെബ്സൈറ്റുമായി ബന്ധിപ്പിക്കാൻ സാധിക്കും.'), ('A', 'A', 'ഓർഡർ വരുമ്പോൾ അവർ വന്ന് സാധനം കൊണ്ടുപോകുന്ന രീതി സെറ്റ് ചെയ്യാം.'), ('V', 'wide', 'കസ്റ്റമർക്ക് അവരുടെ പാഴ്സൽ എവിടെ എത്തിയെന്ന് ട്രാക്ക് ചെയ്യാനും പറ്റും.')],
 'ഈ അറിവ് ഷെയർ ചെയ്യൂ\nഷോപ്പ് തുടങ്ങുന്നവർക്ക്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറി കാര്യങ്ങൾ എളുപ്പമാക്കാം. കൊറിയർ സർവീസുകൾ വെബ്സൈറ്റുമായി ലിങ്ക് ചെയ്യുന്നതിനെക്കുറിച്ച് അറിയൂ. ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make delivery management easy for your online shop. Learn about linking courier services to your website. Send this to a friend starting a business.',
 cap_mg='Online shop-ile delivery karyangal eluppamakkam. Courier services website-umayi link cheyyunnathine kurichu ariyu. Business thudangunna suhruthinu ithu ayachu kodukku.')

duo('spt064', 'handmade_seller', 'B', 'classroom', '3 കാര്യം: ഓൺലൈൻ ഷോപ്പ്\nആരംഭിക്കുന്നതിന് മുൻപ്', [('A', 'wide', 'ആദർശേ, തുടങ്ങുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നിമ്മീ, ഒന്ന് സാധനങ്ങളുടെ സ്റ്റോക്കും വിലയും, രണ്ട് അയച്ചു കൊടുക്കാനുള്ള രീതി.'), ('A', 'A', 'മൂന്ന്, പേയ്മെന്റ് വാങ്ങാൻ ആവശ്യമായ കെവൈസി രേഖകൾ കയ്യിൽ കരുതുക.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ കൃത്യമായാൽ ഷോപ്പ് മാനേജ് ചെയ്യാൻ വളരെ എളുപ്പമായിരിക്കും.')],
 'ആസൂത്രണം ഉണ്ടെങ്കിൽ\nഎല്ലാം എളുപ്പമാണ്', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഒരു ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ തയ്യാറാണോ? സംശയങ്ങൾ താഴെ ചോദിക്കാം.',
 cap_en='3 important things to consider before starting an online shop in Kerala. Is your business plan ready? Ask your doubts below.',
 cap_mg='Oru online shop thudangan agrahikkunnavar shraddhikkenda 3 pradhana karyangal. Ningalude business plan thayyarano? Samshayam thazhe chodikam.')

