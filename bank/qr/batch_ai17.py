# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd088', 'supermarket', 'A', 'office', 'ക്യൂആർ കോഡ് വെക്കാൻ \nവെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'രാഹുലേ, സൂപ്പർമാർക്കറ്റിൽ ക്യൂആർ മെനു വെക്കണമെങ്കിൽ വലിയൊരു വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'നേഹേ, വലിയ വെബ്സൈറ്റ് വേണ്ട, ഒരു ചെറിയ വെബ് ലിങ്ക് ആയാലും മതി.'), ('A', 'A', 'അപ്പോൾ ഇതിന്റെ ഫീച്ചറുകൾ എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'നിങ്ങളുടെ പ്രോജക്ടിന്റെ ആവശ്യങ്ങൾ അനുസരിച്ചാണ് ഓരോ കാര്യങ്ങളും തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ഓൺലൈൻ പെയ്മെന്റ് വേണോ അതോ ഓർഡർ മാത്രം മതിയോ എന്നത് മുൻകൂട്ടി തീരുമാനിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എന്റെ ആവശ്യങ്ങൾ ആദ്യം കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച് \nഫീച്ചറുകൾ തിരഞ്ഞെടുക്കാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ മെനു സെറ്റ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ അനുസരിച്ചാണ് ഇതിന്റെ ഫീച്ചറുകൾ തീരുമാനിക്കുന്നത്. കൂടുതൽ അറിയാൻ മെനു എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you need a website for a QR menu? Learn what features you should look for based on your business needs. Comment MENU for info.',
 cap_mg='QR menu thudangan website venamo? Ningalude business avashyangal anusarichu ithu set cheyyam. Kooduthal ariyan MENU ennu comment cheyyu.')

duo('qrd090', 'restaurant', 'A', 'teashop', 'ഷോപ്പിൽ വരാത്തവർക്കും \nക്യൂആർ അയച്ചു കൊടുക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഷോപ്പിൽ വരാത്തവർക്ക് നമ്മുടെ കയ്യിലുള്ള ഐറ്റംസ് കാണാൻ ഈ ക്യൂആർ ലിങ്ക് അയച്ചു കൊടുക്കാമോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, വാട്സ്ആപ്പിലൂടെ ഈ ലിങ്ക് ആർക്ക് വേണമെങ്കിലും അയക്കാം.'), ('A', 'A', 'അപ്പോൾ അവർക്ക് അവിടെ ഇരുന്നു തന്നെ ഓർഡർ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, അവർ സെലക്ട് ചെയ്യുന്ന ഐറ്റംസ് നേരെ നിങ്ങളുടെ വാട്സ്ആപ്പിൽ മെസ്സേജ് ആയി വരും.'), ('V', 'V', 'ലോക്കൽ ഡെലിവറി ഉള്ളവർക്ക് ഈ രീതി വലിയ ഉപകാരമാകും.'), ('A', 'wide', 'ഇതൊരു ഓൺലൈൻ ഷോപ്പ് പോലെ തന്നെ ഉപയോഗിക്കാമല്ലോ.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന \nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ഷോപ്പിൽ വരാത്ത കസ്റ്റമേഴ്സിലേക്കും നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾ എത്തിക്കാൻ ഡിജിറ്റൽ കാറ്റലോഗ് സഹായിക്കും. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Reach customers even if they are not at your shop using a digital catalogue. Send this to a friend who is starting a new shop.',
 cap_mg='Shop-il varathavarkkum items kanichu kodukkan QR catalogue sahayikkum. Puthiya shop thudangunna koottukaranu ithu ayachu kodukkoo.')

duo('qrd091', 'cafe', 'A', 'classroom', 'ആപ്പുകൾ ഇല്ലാതെ \nമെനു കാണാൻ പറ്റുമോ?', [('A', 'wide', 'ആദർശേ, കസ്റ്റമർക്ക് ഫോണിൽ പുതിയ ആപ്പുകൾ ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യാതെ മെനു കാണാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, പറ്റും, വെറും ഒരു സ്കാനിംഗിലൂടെ ഫോണിലെ സാധാരണ ബ്രൗസറിൽ മെനു തുറക്കാം.'), ('A', 'A', 'അപ്പോൾ സ്റ്റോറേജ് കുറവാണെന്ന പരാതി കസ്റ്റമർ പറയില്ലല്ലോ?'), ('V', 'wide', 'അതെ, ആരും ആപ്പ് ഡൗൺലോഡ് ചെയ്യാൻ താല്പര്യപ്പെടാത്ത ഈ കാലത്ത് ഇതാണ് നല്ലത്.'), ('V', 'V', 'പെട്ടെന്ന് ലോഡ് ആകുന്ന രീതിയിലുള്ള ഡിസൈൻ ആണ് ഇതിന് വേണ്ടത്.'), ('A', 'wide', 'അതുകൊണ്ട് തന്നെ ആർക്കും ഇത് എളുപ്പത്തിൽ ഉപയോഗിക്കാം.')],
 'ഉപയോഗിക്കാൻ എളുപ്പം \nഡിജിറ്റൽ മെനു', topics.CTAS['qr'][0], theme='faq',
 cap_ml='കസ്റ്റമേഴ്സിന് ബുദ്ധിമുട്ടില്ലാതെ മെനു കാണാൻ ക്യൂആർ കോഡ് സഹായിക്കും. ആപ്പുകൾ ഇൻസ്റ്റാൾ ചെയ്യേണ്ട ആവശ്യമില്ല. കൂടുതൽ അറിയാൻ മെനു എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Make it easy for customers to view your menu without downloading any apps. A simple scan is all it takes. Comment MENU to learn more.',
 cap_mg='Apps onnum illathe menu kanam. QR code scan cheythal mathi. Kooduthal ariyan MENU ennu comment cheyyu.')

