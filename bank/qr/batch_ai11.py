# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd054', 'cafe', 'B', 'teashop', 'ക്യൂആർ മെനുവിൽ നിന്നും\nവാട്സ്ആപ്പ് ഓർഡർ സാധിക്കുമോ?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർ ടേബിളിലിരുന്ന് തന്നെ ഓർഡർ വാട്സ്ആപ്പിലേക്ക് അയക്കാൻ പറ്റുന്ന സിസ്റ്റം ഉണ്ടോ?'), ('V', 'V', 'അനൂ, ഉണ്ടല്ലോ, ക്യൂആർ കോഡ് സ്കാൻ ചെയ്ത് ഐറ്റംസ് സെലക്ട് ചെയ്താൽ നേരിട്ട് മെസ്സേജ് വരും.'), ('A', 'A', 'ഇത് ചെയ്യാൻ പ്രത്യേകം ആപ്പുകൾ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'ഒരു ആപ്പും വേണ്ട, ഫോൺ ക്യാമറ വഴി തന്നെ ഇത് എളുപ്പത്തിൽ ചെയ്യാം.')],
 'ഓർഡറുകൾ ഇനി\nവാട്സ്ആപ്പിൽ', topics.CTAS['qr'][0], theme='new',
 cap_ml='നിങ്ങളുടെ കഫെയിൽ ക്യൂആർ വഴി നേരിട്ട് വാട്സ്ആപ്പ് ഓർഡറുകൾ സ്വീകരിക്കാം. ആപ്പുകൾ ഒന്നും ഇല്ലാതെ തന്നെ ഇത് പ്രവർത്തിക്കും. നിങ്ങളുടെ ബിസിനസ് ഗ്രൂപ്പിലേക്ക് ഇത് അയക്കൂ.',
 cap_en='Receive WhatsApp orders directly from your QR menu. No special apps required for customers. Send this to your business group.',
 cap_mg='QR menu vazhi neritto WhatsApp order swikarikkan pattumo? Apps onnum illathe ithu cheyyam. Ithu nungade business group-ilekk ayakkoo.')

duo('qrd055', 'boutique', 'A', 'shop', 'ഷോപ്പിൽ ഒരു ക്യൂആർ\nകാറ്റലോഗ് എങ്ങനെ തുടങ്ങാം?', [('A', 'wide', 'സുരേഷേ, കടയിൽ വരുന്നവർക്ക് എല്ലാ ഡ്രസ്സുകളും പെട്ടെന്ന് കാണിച്ചു കൊടുക്കാൻ പ്രയാസമാണ്.'), ('V', 'V', 'ബിനൂ, കൗണ്ടറിൽ ഒരു ക്യൂആർ കോഡ് വെച്ചാൽ കസ്റ്റമർക്ക് തന്നെ കളക്ഷൻസ് നോക്കാമല്ലോ.'), ('A', 'A', 'അപ്പോൾ സ്റ്റോക്കിൽ ഇല്ലാത്തവ ലിസ്റ്റിൽ നിന്ന് മാറ്റാൻ ബുദ്ധിമുട്ടാകില്ലേ?'), ('V', 'wide', 'ഇല്ല, വെബ്സൈറ്റ് വഴിയോ ലിങ്ക് വഴിയോ എളുപ്പത്തിൽ ഐറ്റംസ് നിയന്ത്രിക്കാം.')],
 'കാറ്റലോഗ് ഇനി\nവിരൽത്തുമ്പിൽ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ബോട്ടീക്കുകളിൽ വരുന്നവർക്ക് നിങ്ങളുടെ എല്ലാ കളക്ഷനുകളും കാണാൻ ഒരു ക്യൂആർ കാറ്റലോഗ് സഹായിക്കും. എങ്ങനെ തുടങ്ങണം എന്ന് അറിയാൻ മെനു എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Showcase your entire boutique collection with a simple QR catalogue. Want to know how to start? Comment MENU below.',
 cap_mg='Boutique-il varunnavarkku ella collections-um kaanikkan QR catalogue sahayikkum. Engane thudangam ennu ariyan MENU ennu comment cheyyoo.')

duo('qrd056', 'bakery', 'B', 'canteen', 'ക്യൂആർ മെനു സെറ്റ്\nചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'അമലേ, ബേക്കറിയിൽ ക്യൂആർ മെനു വെക്കുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'ആതിരേ, സിംഗിൾ പേജ് മതിയോ അതോ കാറ്റഗറി തിരിച്ചുള്ള ലിസ്റ്റ് വേണോ എന്ന് ആദ്യം തീരുമാനിക്കണം.'), ('A', 'A', 'ഇതിൽ ഫോട്ടോകൾ വെക്കുന്നത് കസ്റ്റമർക്ക് കൂടുതൽ താല്പര്യം ഉണ്ടാക്കില്ലേ?'), ('V', 'wide', 'അതെ, ഓരോ പ്രോജക്ടിനും അനുസരിച്ച് ഫീച്ചറുകൾ മാറ്റം വരുത്താൻ ശ്രദ്ധിക്കണം.')],
 'ആവശ്യം അറിഞ്ഞ്\nമാത്രം ചെയ്യൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ബേക്കറികൾക്കായി ഒരു ക്യൂആർ മെനു തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് ഫീച്ചറുകൾ തിരഞ്ഞെടുക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് ചോദിക്കൂ.',
 cap_en='Important things to consider before setting up a QR menu for your bakery. Choose features based on your needs. Ask for more info.',
 cap_mg='Bakery-kkayi QR menu thयाറാkkumbol dhyanikkenda karyangal. Ningade aavashyam anusarichu features thirannidukkuka. Kooduthal ariyan choyikkoo.')

duo('qrd057', 'supermarket', 'A', 'office', 'സൂപ്പർമാർക്കറ്റിലെ തിരക്ക്\nകുറയ്ക്കാൻ ഒരു ക്യൂആർ', [('A', 'wide', 'രാഹുലേ, സൂപ്പർമാർക്കറ്റിൽ സാധനങ്ങൾ തിരയാൻ ആളുകൾക്ക് ബുദ്ധിമുട്ടാണ്, ഇതിന് എന്താണ് പരിഹാരം?'), ('V', 'V', 'നേഹേ, പ്രധാന സ്ഥലങ്ങളിൽ ക്യൂആർ കോഡുകൾ വെച്ചാൽ ഫോണിൽ തന്നെ പ്രോഡക്റ്റ് ലിസ്റ്റ് കാണാം.'), ('A', 'A', 'ഇത് ചെയ്യുന്നതിന് വലിയ ടെക്നിക്കൽ അറിവ് ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, സാധാരണ ഫോൺ ഉപയോഗിക്കാൻ അറിയാവുന്ന ആർക്കും ഇത് എളുപ്പമാണ്.')],
 'തിരക്ക് ഒഴിവാക്കാം\nസ്മാർട്ട് ആകാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='സൂപ്പർമാർക്കറ്റുകളിലെ തിരക്ക് കുറയ്ക്കാനും കസ്റ്റമർക്ക് സാധനങ്ങൾ വേഗത്തിൽ കണ്ടെത്താനും ക്യൂആർ കാറ്റലോഗ് സഹായിക്കും. മെനു എന്ന് കമന്റ് ചെയ്ത് കൂടുതൽ അറിയൂ.',
 cap_en='Reduce rush in supermarkets with a smart QR catalogue. Help customers find products easily. Comment MENU to learn more.',
 cap_mg='Supermarket-ile thirakku kuraykkan QR catalogue sahayikkum. Kooduthal ariyan MENU ennu comment cheyyoo.')
