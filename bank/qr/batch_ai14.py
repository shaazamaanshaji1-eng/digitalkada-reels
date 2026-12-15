# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd069', 'restaurant', 'A', 'office', 'മെനു കാർഡ് ഇടയ്ക്കിടെ\nപ്രിന്റ് ചെയ്യാൻ മടുത്തെങ്കിൽ?', [('A', 'wide', 'രാഹുലേ, ഈ മെനു കാർഡിലെ ഡിഷസ് മാറ്റണമെങ്കിൽ വീണ്ടും പ്രിന്റ് ചെയ്യേണ്ടി വരുമല്ലോ?'), ('V', 'V', 'നേഹേ, അതിനാണ് നമ്മൾ ക്യൂആർ മെനു ഉപയോഗിക്കുന്നത്, കസ്റ്റമർക്ക് സ്കാൻ ചെയ്താൽ മാത്രം മതി.'), ('A', 'A', 'അപ്പോൾ ഡിഷ് മാറ്റിയാൽ പഴയ കോഡ് മാറ്റേണ്ടി വരുമോ?'), ('V', 'wide', 'ഒരിക്കലുമില്ല, കോഡ് മാറ്റാതെ തന്നെ ബാക്ക് എൻഡിൽ ഐറ്റംസും റേറ്റിംഗും എപ്പോ വേണമെങ്കിലും അപ്ഡേറ്റ് ചെയ്യാം.'), ('V', 'V', 'എത്ര ഐറ്റംസ് ഉണ്ട് എന്നതിനനുസരിച്ചാണ് ഇത് എങ്ങനെ സെറ്റ് ചെയ്യണം എന്ന് തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'അതുകൊള്ളാം, പ്രിന്റിംഗ് ലാഭിക്കാനും വേസ്റ്റ് ഒഴിവാക്കാനും ഇത് നല്ലതാണ്.')],
 'ഡിജിറ്റൽ മെനു\nപ്രിന്റിംഗ് കുറയ്ക്കും', topics.CTAS['qr'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ മെനു കാർഡ് അടിക്കടി മാറ്റാൻ ബുദ്ധിമുട്ടുന്നുണ്ടോ? ക്യൂആർ മെനു ഇതിനൊരു പരിഹാരമാണ്. സ്കാൻ ചെയ്യുന്നതിലൂടെ കസ്റ്റമർക്ക് ഏറ്റവും പുതിയ മെനു കാണാൻ സാധിക്കും.',
 cap_en="Tired of reprinting menu cards? QR menus allow you to update items instantly on the customer's phone. Find out how this simplifies restaurant management.",
 cap_mg='Menu card veendum print cheyyan maduttho? QR menu vazhi items eppo venamengilum update cheyyam. Ningalude business-il ithu undo?')

duo('qrd070', 'cafe', 'A', 'cafe', 'ക്യൂആർ മെനു വഴി\nവാട്സ്ആപ്പ് ഓർഡർ എടുക്കാമോ?', [('A', 'wide', 'റോഷാ, ഈ കഫേയിൽ ടേബിളിൽ ഇരുന്നു തന്നെ വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, തീർച്ചയായും, ക്യൂആർ കോഡ് സ്കാൻ ചെയ്ത് ഐറ്റം സെലക്ട് ചെയ്താൽ നേരെ വാട്സ്ആപ്പ് മെസ്സേജ് വരും.'), ('A', 'A', 'അപ്പോൾ കസ്റ്റമർക്ക് വെയിറ്റ് ചെയ്യേണ്ടി വരില്ലല്ലോ?'), ('V', 'wide', 'അതെ, വെയ്റ്റർ വരുന്നത് കാത്തുനിൽക്കാതെ തന്നെ അവർക്ക് മെനു നോക്കി ഓർഡർ അയക്കാം.'), ('V', 'V', 'ഓർഡർ വരുന്നത് ഏത് നമ്പറിലേക്കാണെന്ന് നമ്മൾ മുൻകൂട്ടി സെറ്റ് ചെയ്യണം.'), ('A', 'wide', 'സ്പീഡ് കൂടാനും കസ്റ്റമർക്ക് എളുപ്പമാകാനും ഇത് സഹായിക്കും അല്ലെ.')],
 'നേരിട്ട് ഓർഡർ\nവാട്സ്ആപ്പിൽ എത്തും', topics.CTAS['qr'][0], theme='new',
 cap_ml='കഫേകളിൽ ഓർഡർ എടുക്കാൻ വൈകുന്നുണ്ടോ? ക്യൂആർ കോഡ് വഴി കസ്റ്റമർക്ക് നേരിട്ട് വാട്സ്ആപ്പിൽ ഓർഡർ നൽകാം. കൂടുതൽ വിവരങ്ങൾക്കായി വീഡിയോ കാണുക.',
 cap_en='Enable WhatsApp ordering through QR menus in your cafe. Customers can browse and order instantly without waiting. How does it work for your business?',
 cap_mg='QR menu vazhi WhatsApp order edukkaam. Customer-kku wait cheyyathe order cheyyaan ithu sahajikkum. Ningalude cafe-il ithu thudangano?')

duo('qrd071', 'boutique', 'B', 'shop', 'ബോട്ടീക്കിൽ ഡ്രസ്സുകൾ\nകാണിക്കാൻ ക്യൂആർ മതിയോ?', [('A', 'wide', 'സുരേഷേ, എല്ലാ കളക്ഷനും ഷോപ്പിൽ ഡിസ്പ്ലേ ചെയ്യാൻ സ്ഥലമില്ല, എന്താണ് ഒരു വഴി?'), ('V', 'V', 'ബിനൂ, ഒരു ക്യൂആർ കാറ്റലോഗ് വെച്ചാൽ മതി, കസ്റ്റമർക്ക് ഫോണിൽ എല്ലാ കളക്ഷനും കാണാം.'), ('A', 'A', 'അതിൽ സ്റ്റോക്ക് ഉള്ള ഡ്രസ്സുകൾ മാറ്റാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, പുതിയ സ്റ്റോക്ക് വരുമ്പോൾ ഫോട്ടോ അപ്ഡേറ്റ് ചെയ്താൽ കസ്റ്റമർക്ക് അത് ഉടനെ കാണാം.'), ('V', 'V', 'എത്ര ഡ്രസ്സുകൾ ഉണ്ടെന്നതും ഫോട്ടോയുടെ ക്വാളിറ്റിയും നോക്കിയാണ് ഇത് ഡിസൈൻ ചെയ്യേണ്ടത്.'), ('A', 'wide', 'എങ്കിൽ സ്ഥലപരിമിതി ഉള്ള ഷോപ്പുകൾക്ക് ഇത് വലിയ സഹായമാകും.')],
 'ഡിജിറ്റൽ കാറ്റലോഗ്\nഷോപ്പിലെ സ്പേസ് ലാഭിക്കും', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ബോട്ടീക്കുകളിൽ എല്ലാ കളക്ഷനും പ്രദർശിപ്പിക്കാൻ പ്രയാസമാണോ? ഒരു ഡിജിറ്റൽ ക്യൂആർ കാറ്റലോഗ് വഴി നിങ്ങളുടെ എല്ലാ ഉൽപ്പന്നങ്ങളും കസ്റ്റമർക്ക് കാട്ടിക്കൊടുക്കാം.',
 cap_en='Showcase your entire boutique collection through a QR catalogue. No more space constraints for displaying your stock. Perfect for small boutiques.',
 cap_mg='Boutique-il ella dressum kaanikkan space ille? QR catalogue vazhi ella collections-um customer-kku phone-il kaanikkan saadhikkum.')

duo('qrd073', 'supermarket', 'B', 'canteen', 'സൂപ്പർമാർക്കറ്റിൽ വരാത്തവർക്കും\nക്യൂആർ കാറ്റലോഗ് ഉപകാരപ്പെടുമോ?', [('A', 'wide', 'അമലേ, ഷോപ്പിൽ വരാത്തവർക്ക് നമ്മുടെ കയ്യിലുള്ള സാധനങ്ങൾ എങ്ങനെ കാണിച്ചു കൊടുക്കാം?'), ('V', 'V', 'ആതിരേ, ക്യൂആർ കോഡിന്റെ ലിങ്ക് അവർക്ക് അയച്ചു കൊടുത്താൽ മതി, വീട്ടിലിരുന്നു തന്നെ സ്റ്റോക്ക് നോക്കാം.'), ('A', 'A', 'അതിൽ നിന്ന് അവർക്ക് ഓർഡർ തരാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, വാട്സ്ആപ്പിലേക്കോ വെബ്സൈറ്റിലേക്കോ കണക്ട് ചെയ്ത് ഓർഡർ എടുക്കാം.'), ('V', 'V', 'ഡെലിവറി സൗകര്യം ഉണ്ടെങ്കിൽ അത് കൂടി ഇതിൽ ഉൾപ്പെടുത്തുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'അപ്പോൾ ഷോപ്പിൽ വരാതെ തന്നെ ബിസിനസ് നടക്കും അല്ലെ.')],
 'വീട്ടിലിരുന്നും\nഷോപ്പിംഗ് നടത്താം', topics.CTAS['qr'][0], theme='new',
 cap_ml='സൂപ്പർമാർക്കറ്റിലെ സാധനങ്ങൾ വീട്ടിലിരുന്നു തന്നെ കസ്റ്റമർക്ക് കാണാൻ ഡിജിറ്റൽ കാറ്റലോഗ് സഹായിക്കുന്നു. ഇത് ബിസിനസ് വർദ്ധിപ്പിക്കാൻ സഹായിക്കും.',
 cap_en='Enable home browsing for your supermarket with a QR catalogue link. Customers can check stock and order from home. A great way to boost sales.',
 cap_mg='Supermarket-il varaathe thanne stock ariyaan QR catalogue link sahajikkum. Home delivery business-inu ithu nallathaanu.')

duo('qrd074', 'restaurant', 'A', 'hotellobby', 'ക്യൂആർ മെനുവിനും\nവെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'ജെയ്സൺ, ഈ ടേബിളിൽ വെക്കുന്ന ക്യൂആർ മെനു പ്രവർത്തിക്കാൻ വെബ്സൈറ്റ് നിർബന്ധമാണോ?'), ('V', 'V', 'നീതൂ, വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ കൂടുതൽ ഫീച്ചേഴ്സ് കിട്ടും, പക്ഷെ ഒരു പിഡിഎഫ് ലിങ്ക് ആയാലും മതി.'), ('A', 'A', 'ഏതാണ് കൂടുതൽ നല്ലത്?'), ('V', 'wide', 'വെബ്സൈറ്റ് ഫോർമാറ്റിൽ ആണെങ്കിൽ കസ്റ്റമർക്ക് ഐറ്റംസ് സെർച്ച് ചെയ്യാനും ഫിൽറ്റർ ചെയ്യാനും എളുപ്പമാണ്.'), ('V', 'V', 'നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ അനുസരിച്ചാണ് ഇതിന്റെ സ്ട്രക്ചർ തീരുമാനിക്കേണ്ടത്.'), ('A', 'wide', 'മനസ്സിലായി, അപ്പോൾ സിമ്പിൾ ആയോ അഡ്വാൻസ്ഡ് ആയോ ഇത് ചെയ്യാം.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ മെനു സെറ്റ് ചെയ്യുമ്പോൾ വെബ്സൈറ്റ് വേണോ അതോ പിഡിഎഫ് മതിയോ? നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾക്കനുസരിച്ച് ഇത് തിരഞ്ഞെടുക്കാം. പുതിയ ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you need a website for a QR menu? Learn the difference between PDF links and interactive digital menus. Send this to a friend starting a new business.',
 cap_mg='QR menu-inu website venamo? PDF mathiyo? Puthiya shop thudanguna kootukaaranu ithu ayachu kodukkoo.')
