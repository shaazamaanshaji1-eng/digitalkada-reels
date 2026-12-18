# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd117', 'cafe', 'A', 'cafe', 'ക്യൂആർ മെനു കണ്ട ശേഷം\nനേരെ വാട്സ്ആപ്പ് ഓർഡർ സാധ്യമാണോ?', [('A', 'wide', 'റോഷാ, കഫേയിലെ ക്യൂആർ വഴി വാട്സ്ആപ്പ് ഓർഡർ എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, പറ്റും, ഫോണിൽ മെനു കണ്ട ശേഷം കസ്റ്റമർക്ക് വാട്സ്ആപ്പിലേക്ക് മെസ്സേജ് അയക്കാം.'), ('A', 'A', 'ഓർഡർ ചെയ്യുന്ന ഐറ്റംസ് നമുക്ക് വ്യക്തമായി കിട്ടുമോ?'), ('V', 'wide', 'ഉവ്വ്, തെരഞ്ഞെടുത്ത സാധനങ്ങളുടെ ലിസ്റ്റ് നേരിട്ട് മെസ്സേജ് ആയി വരും.'), ('V', 'V', 'ഏതൊക്കെ പേജുകൾ വേണം എന്നതിന് അനുസരിച്ചാണ് നിർമ്മാണ സമയം മാറുന്നത്.'), ('A', 'wide', 'ഇത് കഫേയ്ക്ക് വലിയ സഹായം ആകുമല്ലോ.')],
 'ക്യൂആർ വഴി വാട്സ്ആപ്പ്\nഓർഡറുകൾ വേഗത്തിലാക്കാം', topics.CTAS['qr'][0], theme='crm',
 cap_ml='കഫേകളിൽ ക്യൂആർ മെനു നോക്കി നേരിട്ട് വാട്സ്ആപ്പിലേക്ക് ഓർഡർ അയക്കാൻ സാധിക്കും. കസ്റ്റമർക്ക് എളുപ്പത്തിൽ ഓർഡർ നൽകാം. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ചോദിക്കൂ.',
 cap_en='Customers can select items from the QR menu and send orders directly to your WhatsApp. Makes taking orders fast and simple. Let us know your questions.',
 cap_mg='Cafe-yil QR menu nokki neere WhatsApp-ilekku order ayakkaam. Customer-ku eluppathil order nalkam. Samshayam ullavar chodikkhoo.')

duo('qrd118', 'boutique', 'B', 'shop', 'തുണിക്കടകളിൽ ഒരു ക്യൂആർ\nകാറ്റലോഗ് എന്തിനാണ് വെക്കുന്നത്?', [('A', 'wide', 'സുരേഷേ, ബോട്ടീക്കിൽ വരുന്നവർക്ക് കാണാൻ ക്യൂആർ കാറ്റലോഗ് വെക്കാമോ?'), ('V', 'V', 'ബിനൂ, വെക്കാം, പുതിയ ഡ്രസ്സുകളുടെ വിവരങ്ങളും ചിത്രങ്ങളും അതിൽ കൊടുക്കാം.'), ('A', 'A', 'സ്റ്റോക്ക് തീരുമ്പോൾ അത് മാറ്റാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'wide', 'അല്ല, വെബ്സൈറ്റ് വഴി എളുപ്പത്തിൽ സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യാം.'), ('V', 'V', 'ഹോസ്റ്റിംഗും ഫീച്ചറുകളും നോക്കിയാണ് ഇതിന്റെ പ്ലാനുകൾ തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'എന്നാൽ പുതിയ കളക്ഷൻ ഇങ്ങനെ കൊടുക്കാം.')],
 'ബോട്ടീക് ഐറ്റംസ് ഫോണിൽ\nക്യൂആർ കാറ്റലോഗ് കാണിക്കാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='ബോട്ടീക്കുകളിൽ ഡ്രസ്സുകളുടെ പുതിയ കളക്ഷൻ കാണിക്കാൻ ക്യൂആർ കാറ്റലോഗ് ഉപയോഗിക്കാം. സ്റ്റോക്ക് വിവരങ്ങൾ എളുപ്പത്തിൽ മാറ്റി നൽകാം. അറിയാൻ MENU എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Show your latest boutique collections to customers using a QR catalogue. Update stock details anytime on their phones. Comment MENU for details.',
 cap_mg='Boutique-il dress collection kaanikkaan QR catalogue upayogikkaam. Stock details eluppathil maattaam. Ariyaan MENU ennu comment cheyyu.')

duo('qrd119', 'bakery', 'B', 'shop', 'ബേക്കറി ഐറ്റംസ് കാണിക്കാൻ\nക്യൂആർ കോഡ് ഉപകരിക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ബേക്കറിയിലെ കേക്കുകളുടെ വിവരങ്ങൾ ക്യൂആർ വഴി നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, കേക്കിന്റെ മോഡലുകളും റേഞ്ചും ക്യൂആറിൽ ലിങ്ക് ചെയ്യാം.'), ('A', 'A', 'ഓർഡർ നേരിട്ട് എടുക്കാൻ ഇതിലൂടെ സാധിക്കുമോ?'), ('V', 'wide', 'പറ്റും, വാട്സ്ആപ്പ് വഴിയോ ഫോം വഴിയോ ഓർഡറുകൾ സ്വീകരിക്കാം.'), ('V', 'V', 'ആവശ്യമായ ഫീച്ചറുകൾ എന്തൊക്കെയാണെന്ന് ആദ്യം വ്യക്തമാക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് ബേക്കറിയിൽ ഉടൻ ചെയ്യാം.')],
 'കേക്കുകളും മധുരങ്ങളും\nക്യൂആർ വഴി കാണിക്കാം', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ബേക്കറിയിലെ വിവിധ കേക്കുകളും വിഭവങ്ങളും ക്യൂആർ കോഡ് വഴി ഫോണിൽ കാണിക്കാം. വാട്സ്ആപ്പ് വഴി ഓർഡറുകൾ എളുപ്പമാക്കാം. വിശദാംശങ്ങൾക്കായി ചോദിക്കൂ.',
 cap_en='Display your bakery cakes and menu digitally with a QR code. Allow customers to order via WhatsApp easily. Contact us for details.',
 cap_mg='Bakery-ile cake-ukalum bakery items-um QR code vazhi phone-il kaanikkaam. WhatsApp order eluppamaakkaam. Ariyaan chodikkhoo.')

duo('qrd120', 'supermarket', 'B', 'office', 'സൂപ്പർമാർക്കറ്റിൽ ക്യൂആർ കാറ്റലോഗ്\nചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'രാഹുലേ, സൂപ്പർമാർക്കറ്റിന് ക്യൂആർ കാറ്റലോഗ് ചെയ്യുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, എത്ര പ്രോഡക്റ്റുകൾ കൊടുക്കണം എന്നത് ആദ്യം തീരുമാനിക്കണം.'), ('A', 'A', 'ക്യൂആർ കോഡ് എവിടെയാണ് വെക്കേണ്ടത്?'), ('V', 'wide', 'കൗണ്ടറിലോ പരസ്യ ബോർഡുകളിലോ സൗകര്യപ്രദമായി വെക്കാം.'), ('V', 'V', 'സിസ്റ്റത്തിന്റെ വലിപ്പവും മെയിന്റനൻസും അനുസരിച്ചാണ് സമയം മാറുന്നത്.'), ('A', 'wide', 'ശരിയായ രീതി നോക്കി ചെയ്തെടുക്കാം.')],
 'ഡിജിറ്റൽ കാറ്റലോഗ് വഴി\nവിവരങ്ങൾ വേഗത്തിൽ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='സൂപ്പർമാർക്കറ്റുകൾക്ക് ഡിജിറ്റൽ ക്യൂആർ കാറ്റലോഗ് ചെയ്യുമ്പോൾ ഉൽപ്പന്നങ്ങളുടെ എണ്ണവും ആവശ്യമായ ഫീച്ചറുകളും മനസിലാക്കണം. കൂടുതൽ അറിയാൻ MENU എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Before setting up a QR catalogue for your supermarket, decide the number of items and features needed. Comment MENU to learn more.',
 cap_mg='Supermarket-in QR catalogue cheyyum munpu items-um features-um theerumanikkanam. Kooduthal ariyaan MENU ennu comment cheyyu.')

duo('qrt121', 'restaurant', 'B', 'cafe', '3 കാര്യം: ക്യൂആർ മെനു\nചെയ്യുന്നതിന് മുമ്പ് അറിയാൻ', [('A', 'wide', 'റോഷാ, റെസ്റ്റോറന്റിൽ ക്യൂആർ മെനു വെക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഏതാണ്?'), ('V', 'V', 'ആൽവിനേ, ഒന്ന്, വിവരങ്ങൾ മാറ്റാൻ എളുപ്പമുള്ള സിസ്റ്റം വേണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഫോണിൽ കൃത്യമായി പേജ് ലോഡ് ആകുന്നു എന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'മൂന്ന്, വാട്സ്ആപ്പ് ഓർഡർ സൗകര്യം വേണോ എന്ന് തീരുമാനിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെച്ച് ചെയ്യാം.')],
 'കൃത്യമായി മനസ്സിലാക്കി\nക്യൂആർ മെനു ചെയ്യാം', topics.CTAS['qr'][0], theme='tip',
 cap_ml='റെസ്റ്റോറന്റിനായി ക്യൂആർ മെനു തയ്യാറാക്കുമ്പോൾ എളുപ്പത്തിൽ വിവരങ്ങൾ മാറ്റാമോ, മൊബൈൽ പേജ് സ്പീഡ് ഉണ്ടോ, ഓർഡർ ഫീച്ചർ ഉണ്ടോ എന്ന് ഉറപ്പാക്കണം. MENU എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to check before starting a QR menu: easy updating, mobile loading speed, and WhatsApp order options. Comment MENU to get started.',
 cap_mg='QR menu thudangum munpu eppol venamengilum maattaamo, mobile loading speed, order option ulladho ennu nokkanam. MENU ennu comment cheyyu.')

