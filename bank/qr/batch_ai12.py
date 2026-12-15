# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd059', 'cafe', 'B', 'cafe', 'കസ്റ്റമർക്ക് വെയിറ്റ് ചെയ്യാതെ\nഓർഡർ ചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'റോഷാ, കഫെയിൽ തിരക്കാകുമ്പോൾ ഓർഡർ എടുക്കാൻ വൈകുന്നുണ്ട്.'), ('V', 'V', 'ആൽവിനേ, ടേബിളിൽ ഒരു ക്യൂആർ കോഡ് വെച്ചാൽ കസ്റ്റമർക്ക് തന്നെ നോക്കാം.'), ('A', 'A', 'അതിൽ നിന്ന് നേരിട്ട് ഓർഡർ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'വാട്സ്ആപ്പിലേക്ക് ലിങ്ക് ചെയ്താൽ നേരിട്ട് മെസേജ് വരും.'), ('V', 'V', 'കിച്ചണിൽ വിവരം പെട്ടെന്ന് എത്തും, സമയം ലാഭിക്കാം.'), ('A', 'wide', 'ഇത് നല്ല ഐഡിയ ആണല്ലോ, പെട്ടെന്ന് നടക്കും.')],
 'തിരക്ക് കുറയ്ക്കാൻ\nക്യൂആർ മെനു', topics.CTAS['qr'][0], theme='new',
 cap_ml='കഫെയിലെ തിരക്ക് നിയന്ത്രിക്കാൻ ഡിജിറ്റൽ മെനു സഹായിക്കും. കസ്റ്റമർക്ക് സ്വന്തം ഫോണിൽ നിന്ന് ഓർഡർ ചെയ്യാം. നിങ്ങളുടെ കഫെയിൽ ഇത് വേണോ?',
 cap_en='Reduce the rush at your cafe with a digital QR menu. Let customers order directly from their phones. Want this for your cafe?',
 cap_mg='Cafe-ile thirakku kuraykkan digital menu sahayikkum. Customerkku swantham phonil ninnu order cheyyam. Ningalkku ithu veno?')

duo('qrd060', 'boutique', 'A', 'office', 'ഷോപ്പിലെ എല്ലാ തുണികളും\nഫോണിൽ കാണാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ബുട്ടീക്കിലെ എല്ലാ കളക്ഷനും കസ്റ്റമർക്ക് കാണിച്ചു കൊടുക്കാൻ പാടാണ്.'), ('V', 'V', 'നേഹേ, ഒരു ക്യൂആർ കാറ്റലോഗ് ഉണ്ടാക്കിയാൽ ഫോണിൽ നോക്കാൻ പറ്റും.'), ('A', 'A', 'അതായത് കടയിൽ വരാത്തവർക്കും അയച്ചു കൊടുക്കാമോ?'), ('V', 'wide', 'പിന്നെന്താ, ലിങ്ക് വഴി ലോകത്ത് എവിടെയും അയക്കാം.'), ('V', 'V', 'ഏതൊക്കെ സ്റ്റോക്ക് ഉണ്ടെന്ന് ഇതിലൂടെ അവർക്ക് അറിയാം.'), ('A', 'wide', 'എങ്കിൽ കസ്റ്റമർക്ക് സെലക്ഷൻ എളുപ്പമാകുമല്ലോ.')],
 'കളക്ഷനുകൾ ഇനി\nവിരൽത്തുമ്പിൽ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബുട്ടീക്കിലെ തുണികൾ കസ്റ്റമർക്ക് കാണാൻ ഒരു ക്യൂആർ കാറ്റലോഗ് ഒരുക്കാം. ഡിജിറ്റൽ ഷോപ്പിംഗ് എളുപ്പമാക്കൂ. വിവരങ്ങൾക്ക് മെസേജ് അയക്കൂ.',
 cap_en='Make your boutique collections accessible via a QR catalogue. Let customers browse easily from anywhere. Message us for details.',
 cap_mg='Boutique collection kaanan QR catalogue orukkam. Digital shopping eluppamakkunnu. Vivarangalkku message ayaykku.')

duo('qrd061', 'bakery', 'A', 'shop', 'ക്യൂആർ മെനുവിൽ നിന്ന്\nഓർഡർ വരുന്നത് എങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, ബേക്കറിയിൽ ക്യൂആർ വെച്ചാൽ ഓർഡർ എങ്ങോട്ടാണ് വരിക?'), ('V', 'V', 'ബിനൂ, നിങ്ങളുടെ വാട്സ്ആപ്പിലേക്ക് ഓർഡർ ലിസ്റ്റ് നേരിട്ട് വരും.'), ('A', 'A', 'അപ്പോൾ കസ്റ്റമർക്ക് ആപ്പ് ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യണ്ടേ?'), ('V', 'wide', 'ഒന്നും വേണ്ട, ഫോൺ ക്യാമറ വെച്ച് സ്കാൻ ചെയ്താൽ മതി.'), ('V', 'V', 'ഐറ്റം സെലക്ട് ചെയ്ത് സെൻഡ് അടിച്ചാൽ നിങ്ങൾക്ക് കിട്ടും.'), ('A', 'wide', 'ഇത് വളരെ സിമ്പിൾ ആണല്ലോ, എനിക്ക് ഇഷ്ടപ്പെട്ടു.')],
 'ആപ്പുകൾ വേണ്ട\nസ്കാൻ ചെയ്താൽ മതി', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ബേക്കറി ഉടമകൾക്ക് ഒരു സന്തോഷവാർത്ത. ആപ്പുകൾ ഇല്ലാതെ തന്നെ ക്യൂആർ വഴി ഓർഡർ സ്വീകരിക്കാം. കൂടുതൽ അറിയാൻ താല്പര്യമുണ്ടോ?',
 cap_en='Great news for bakery owners. Receive orders via QR without any apps. Interested to know more about this?',
 cap_mg='Bakery udamakalkku QR vazhi order swikarikkan ippo eluppam. Appukal onnum venda. Kooduthal ariyan thalparyamundo?')

duo('qrd062', 'supermarket', 'B', 'canteen', 'സൂപ്പർമാർക്കറ്റിലെ തിരക്ക്\nക്യൂആർ കോഡ് മാറ്റുമോ?', [('A', 'wide', 'അമലേ, സൂപ്പർമാർക്കറ്റിൽ സാധനങ്ങൾ തിരയാൻ കസ്റ്റമർക്ക് ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ആതിരേ, സെക്ഷനുകൾ തിരിച്ചുള്ള ലിസ്റ്റ് ഒരു ക്യൂആർ കോഡിൽ നൽകാം.'), ('A', 'A', 'അപ്പോൾ അവർക്ക് ഫോണിൽ നോക്കി സാധനം എടുക്കാമോ?'), ('V', 'wide', 'അതെ, ഏതൊക്കെ റാക്കിൽ എന്തൊക്കെ ഉണ്ടെന്ന് അറിയാൻ പറ്റും.'), ('V', 'V', 'പ്രത്യേക ഓഫറുകൾ ഉണ്ടെങ്കിലും അതിൽ കാണിക്കാം.'), ('A', 'wide', 'ഇത് വന്നാൽ കസ്റ്റമർക്ക് ഒരുപാട് സമയം ലാഭിക്കാം.')],
 'ഷോപ്പിംഗ് ഇനി\nകൂടുതൽ വേഗത്തിൽ', topics.CTAS['qr'][0], theme='new',
 cap_ml='സൂപ്പർമാർക്കറ്റിലെ സാധനങ്ങൾ എളുപ്പത്തിൽ കണ്ടെത്താൻ ഡിജിറ്റൽ ഗൈഡ് ഒരുക്കാം. കസ്റ്റമർ ഷോപ്പിംഗ് എളുപ്പമാക്കാൻ ഈ വഴി നോക്കൂ. മെസേജ് ചെയ്യൂ.',
 cap_en='Help customers find items in your supermarket with a digital guide. Improve the shopping experience today. Message us.',
 cap_mg='Supermarketil sadhanangal thirayan digital guide orukkam. Shopping eluppamakkunnu. Detailsinu message cheyyu.')

duo('qrd063', 'cafe', 'B', 'teashop', 'പുതിയ കഫെ തുടങ്ങുന്നവർക്ക്\nക്യൂആർ കോഡ് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ഞാൻ ഒരു കഫെ തുടങ്ങുകയാണ്, കാർഡ് പ്രിന്റ് ചെയ്യണോ?'), ('V', 'V', 'അനൂ, ആദ്യം ഒരു ക്യൂആർ മെനു സെറ്റ് ചെയ്യുന്നതാണ് ബുദ്ധി.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'തുടക്കത്തിൽ മെനുവിൽ മാറ്റങ്ങൾ വരുത്താൻ ഇത് എളുപ്പമാണ്.'), ('V', 'V', 'ഡിജിറ്റൽ ആകുമ്പോൾ പ്രിന്റിംഗ് ചിലവ് ഒഴിവാക്കാം.'), ('A', 'wide', 'ശരിയാണ്, പുതിയ സംരംഭം തുടങ്ങുന്നവർക്ക് ഇത് നല്ലതാണ്.')],
 'പുതിയ സംരംഭകർക്ക്\nഈ അറിവ് അയക്കൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='പുതിയ കഫെ തുടങ്ങുന്നവർക്കായി ഈ അറിവ് ഷെയർ ചെയ്യൂ. പ്രിന്റിംഗ് ചിലവ് കുറയ്ക്കാൻ ക്യൂആർ മെനു സഹായിക്കും. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this tip with someone starting a new cafe. A QR menu helps save on printing costs. Send this to them now.',
 cap_mg='Puthiya cafe thudangunnvarkku ithu share cheyyu. Printing chilavu kuraykkan QR menu sahayikkum. Ee video avarkku ayachu kodukku.')

