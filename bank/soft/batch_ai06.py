# soft: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd026', 'trader', 'B', 'shop', 'എക്സൽ മതിയാകില്ലേ? സോഫ്റ്റ്വെയർ വേണോ?', [('A', 'wide', 'സുരേഷേ, എക്സത്തിൽ കണക്കുകൾ കൈകാര്യം ചെയ്യരുത്.'), ('V', 'V', 'ബിനൂ, എപ്പോഴാണ് സ്വിച്ച് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഡാറ്റ വളരുന്നത് കണ്ടാൽ മാത്രം മാറ്റൂ.'), ('V', 'wide', 'പ്രോസസ് കൃത്യമായാൽ മാത്രം ടൂൾ വേണം.')],
 'ഡാറ്റ നഷ്ടപ്പെടരുത്.\nപ്രോസസ് കൃത്യമാക്കൂ.', topics.CTAS['soft'][0], theme='faq',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് അല്ല, ഓൺലൈൻ ഷോപ്പ് അല്ല. എക്സൽ കണക്കുകൾ നോക്കുമ്പോൾ തലകുത്തനെയാകുന്നോ? സോഫ്റ്റ്വെയർ വേണോ എന്ന് ചോദിക്കുന്നവർ കൂടുതലാണ്. നിങ്ങളുടെ ബിസിനസ് പ്രോസസ്സ് എക്സലിൽ മതിയാകാത്തതുകൊണ്ടാണോ?',
 cap_en='Is your Excel managing your business well? Many owners ask if they need software. It depends on your process complexity, not just size. Is your data getting lost?',
 cap_mg='Excel business il manage cheyyunnaal? Software venumo enna chodikkanar kuduthelo. Process complexity ippol mathi, size illa. Data neishta pepdethallay?')

duo('swd027', 'manufacturer', 'A', 'office', 'സ്റ്റാഫ് മാറിയാൽ ഡാറ്റ പോവുമോ?', [('A', 'wide', 'രാഹുലേ, പ്രൈവറ്റ് ഐഡി ഉപയോഗിക്കരുത്.'), ('V', 'V', 'നേഹേ, എന്തുകൊണ്ട് അത് അപകടമാണ്?'), ('A', 'A', 'കമ്പനി അക്കൗണ്ട് ഉപയോഗിക്കൂ.'), ('V', 'wide', 'ഡാറ്റ ബിസിനസിന്റെ സ്വത്താണ്.')],
 'സ്റ്റാഫ് മാറും.\nഡാറ്റ മാറരുത്.', topics.CTAS['soft'][0], theme='new',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് അല്ല, ഓൺലൈൻ ഷോപ്പ് അല്ല. സ്റ്റാഫ് ജോബിൽ നിന്ന് പോയപ്പോൾ എല്ലാ ക്ലയന്റ് ഡാറ്റയും അവരുടെ ഫോണിൽ നിന്നും പോയി. ഇത് ഇപ്പോൾ കേരളത്തിലെ പല സ്ഥാപനങ്ങളിലും സംഭവിക്കുന്നു. നിങ്ങളുടെ ഡാറ്റ സെക്കിയൂർ ആണോ?',
 cap_en='When an employee leaves, do they take your business data with them? This is a common risk in Kerala businesses. Use company accounts, not personal ones. Is your data secure?',
 cap_mg='Staff jobil ninnu poyapole client data avude phone-il ninnu poyithay. Ith Ippole Kerala le palar sthabanangalilum sambhavikkunnu. Company account use cheyyu. Data secure-ayonno?')

duo('swd029', 'service_business', 'A', 'cafe', 'റെഡിമെയ്ഡ് വേണോ കസ്റ്റം വേണോ?', [('A', 'wide', 'റോഷാ, സാധാരണ പ്രോസസ്സിന് റെഡിമെയ്ഡ് മതി.'), ('V', 'V', 'ആൽവിനേ, എപ്പോഴാണ് കസ്റ്റം വേണ്ടത്?'), ('A', 'A', 'ബിസിനസ് പ്രോസസ്സ് അപൂർവ്വമായാൽ മാത്രം.'), ('V', 'wide', 'ആവശ്യം ഉറപ്പിക്കൂ, പിന്നെ തിരഞ്ഞെടുക്കൂ.')],
 'ആവശ്യം കൃത്യം.\nതിരഞ്ഞെടുപ്പ് കൃത്യം.', topics.CTAS['soft'][0], theme='faq',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് അല്ല, ഓൺലൈൻ ഷോപ്പ് അല്ല. റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ വേണോ, കസ്റ്റം വേണോ? ഇത് നിങ്ങളുടെ ബിസിനസ്സ് പ്രോസസ്സിന്റെ സ്വഭാവത്തെ ആശ്രയിച്ചിരിക്കുന്നു. സാധാരണ പ്രോസസ്സുകൾക്ക് റെഡിമെയ്ഡ് മതിയാകും. നിങ്ങളുടെ പ്രോസസ്സ് അപൂർവ്വമാണോ?',
 cap_en='Custom vs Ready-made software: which one is right for you? It depends on how unique your business process is. Common needs are often enough with ready tools. Is your process unique?',
 cap_mg='Custom vs Ready-made software: entha right? Business process unique-ayalloo. Common needs-kum ready tools mathi. Your process unique-ayonno?')

duo('swd030', 'agency', 'B', 'office', 'ഈ 3 കാര്യം മറക്കരുത്.', [('A', 'wide', 'രാഹുലേ, 1. പ്രോസസ്സ് ഡോക്യുമെന്റ് ചെയ്യുക.'), ('V', 'V', 'നേഹേ, 2. യൂസർ ആക്സസ് കൃത്യമാക്കുക.'), ('A', 'A', '3. റിപ്പോർട്ട് ആവശ്യകത പരിശോധിക്കുക.'), ('V', 'wide', 'ഇവ കഴിഞ്ഞാൽ തിരഞ്ഞെടുപ്പ് എളുപ്പം.')],
 'പ്രോസസ്, ആക്സസ്, റിപ്പോർട്ട്.\nഇവ കൃത്യമാക്കൂ.', topics.CTAS['soft'][0], theme='new',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് അല്ല, ഓൺലൈൻ ഷോപ്പ് അല്ല. സോഫ്റ്റ്വെയർ തിരഞ്ഞെടുക്കുമ്പോൾ ഏറ്റവും ചെറിയ പിശക്കാണ് പ്രോസസ്സ് ഡോക്യുമെന്റ് ചെയ്യാതിരിക്കുക. ആക്സസ് ക്രമീകരണവും റിപ്പോർട്ട് ആവശ്യകതയും കൃത്യമാക്കണം. നിങ്ങൾ ഇത് ചെയ്തുവെച്ചിട്ടുണ്ടോ?',
 cap_en='The biggest mistake when choosing software is skipping process documentation. You must also define user access and report needs clearly. This makes the final decision much easier. Have you documented your process?',
 cap_mg='Software choose cheyyum pol biggest mistake process document cheyyatil irukku. User access report needs clear-akkum. Final decision easy. Process document cheythi undonno?')

duo('swd031', 'trader', 'A', 'teashop', 'ഇത് നിങ്ങളുടെ സൗഹൃദത്തിന് അയയ്ക്കൂ.', [('A', 'wide', 'വിഷ്ണൂ, ബിസിനസ് കണക്കുകൾ ഫോണിൽ മാത്രം.'), ('V', 'V', 'അനൂ, ഇത് അപകടമാണോ?'), ('A', 'A', 'കൺക്ലൂഷൻ: ഒരു ഇടത് സേവ് ചെയ്യൂ.'), ('V', 'wide', 'ഡാറ്റ സൗഹൃദത്തിന്റെ കൈയിൽ വരുത്തരുത്.')],
 'നിങ്ങൾക്ക് വേണ്ടവർ.\nഇത് അയയ്ക്കൂ.', topics.CTAS['soft'][0], theme='crm',
 cap_ml='ബിസിനസ് വെബ്സൈറ്റ് അല്ല, ഓൺലൈൻ ഷോപ്പ് അല്ല. നിങ്ങളുടെ സൗഹൃദം ഒരു പുതിയ ഷോപ്പ് തുടങ്ങുകയാണ്. അവരുടെ ബിസിനസ് കണക്കുകൾ എവിടെ സേവ് ചെയ്യുന്നു? ഇത് അവർക്ക് അറിയിക്കണം. നിങ്ങളുടെ സൗഹൃദത്തെ ഇത് അയയ്ക്കൂ.',
 cap_en='Your friend is starting a new shop. Where are they saving their business data? This is a critical security issue. Send this to your friend who is starting a business.',
 cap_mg='Your friend starting a new shop. Business data evide save cheyyunnaal? Ith critical security issue. Send this to your friend.')
