# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd221', 'cafe', 'B', 'cafe', 'ക്യൂആർ വഴി\nവാട്സ്ആപ്പ് ഓർഡർ വരുന്നത് എങ്ങനെ?', [('A', 'wide', 'റോഷാ, കഫേയിലെ ക്യൂആർ വഴി കസ്റ്റമർക്ക് വാട്സ്ആപ്പിലേക്ക് ഓർഡർ അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, പറ്റും, ക്യൂആർ സ്കാൻ ചെയ്ത് വിഭവങ്ങൾ തിരഞ്ഞെടുത്ത് ഒറ്റ ക്ലിക്കിൽ വാട്സ്ആപ്പിലേക്ക് അയക്കാം.'), ('A', 'A', 'അത് സ്റ്റാഫിന് മനസ്സിലാക്കാൻ എളുപ്പമാണോ?'), ('V', 'wide', 'ടേബിൾ നമ്പറും ഓർഡർ ചെയ്ത വിഭവങ്ങളും വ്യക്തമായി മെസ്സേജായി ലഭിക്കും.'), ('V', 'V', 'ഓർഡറുകൾ തെറ്റാതെ എടുക്കാനും പെട്ടെന്ന് സപ്ലൈ ചെയ്യാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് കഫേയിലെ തിരക്ക് കുറയ്ക്കുമല്ലോ!')],
 'ഓർഡറുകൾ ഫോണിൽ\nപെട്ടെന്ന് സ്വീകരിക്കാം!', topics.CTAS['qr'][0], theme='crm',
 cap_ml='കഫേകളിൽ ക്യൂആർ മെനു വഴി കസ്റ്റമർക്ക് നേരിട്ട് വാട്സ്ആപ്പിലേക്ക് ഓർഡർ അയക്കാം. ഇത് തിരക്ക് കുറയ്ക്കാനും കൃത്യത കൂട്ടാനും സഹായിക്കും. നിങ്ങളുടെ കഫേയിൽ ഇത് വേണമെന്നുണ്ടോ?',
 cap_en='Customers can send orders directly to WhatsApp using a QR menu at cafes. This reduces rush and improves accuracy. Would you like this for your cafe?',
 cap_mg='Cafe-kalil QR menu vazhi customer-kku nerittu WhatsApp-ilekku order ayakkaam. Ithu thirakku kurakkaanum krithyatha kootaanum sahaayikkum. Ungalude cafe-yil ithu venamennundo?')

duo('qrd223', 'bakery', 'A', 'canteen', 'ക്യൂആർ മെനുവിന്റെ\nബജറ്റ് തീരുമാനിക്കുന്നത് എന്ത്?', [('A', 'wide', 'അമലേ, ബേക്കറിയിലേക്ക് ഒരു ക്യൂആർ മെനു ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ആതിരേ, മെനുവിലെ ഐറ്റങ്ങളുടെ എണ്ണവും ആവശ്യമായ ഫീച്ചറുകളുമാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'നേരിട്ട് ഓർഡർ ചെയ്യാനുള്ള ഫീച്ചർ വേണമെങ്കിലോ?'), ('V', 'wide', 'ഓർഡറിംഗ് സിസ്റ്റവും ഓൺലൈൻ പേയ്മെന്റും വേണമെങ്കിൽ മാറ്റങ്ങൾ വരും.'), ('V', 'V', 'ലളിതമായ കാറ്റലോഗ് ആണോ അതോ ഓർഡർ കൂടി വേണോ എന്ന് ആദ്യം തീരുമാനിക്കണം.'), ('A', 'wide', 'ആവശ്യമായ ഫീച്ചറുകൾ മനസ്സിലാക്കി പ്ലാൻ ചെയ്യാം.')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച്\nസിസ്റ്റം തിരഞ്ഞെടുക്കാം!', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ബേക്കറികൾക്ക് ഡിജിറ്റൽ മെനു ചെയ്യുമ്പോൾ എത്ര വിഭവങ്ങൾ ഉണ്ടെന്നും ഓർഡറിംഗ് വേണമോ എന്നും കൃത്യമായി പ്ലാൻ ചെയ്യണം. നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായ ഫീച്ചറുകൾ തിരഞ്ഞെടുക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='When planning a digital menu, consider the number of items and whether ordering features are needed. Choose features based on your business needs. Want to learn more?',
 cap_mg='Bakery-kalkku digital menu cheyyumbol ethra items undennum ordering venamo ennum krithyamaayi plan cheyyaam. Ungalude business-inu enthaanu aavashyam?')

duo('qrd225', 'restaurant', 'A', 'gulfoffice', 'ഡിജിറ്റൽ മെനുവിൽ\nഡെവലപ്പർ മാറ്റങ്ങൾ വരുത്തുമോ?', [('A', 'wide', 'ആസിഫേ, വെബ്സൈറ്റ് മെനു ചെയ്യുമ്പോൾ അഡ്മിൻ ആക്സസ് നമ്മുടെ പേരിൽ തന്നെ കിട്ടുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, അഡ്മിൻ ആക്സസും ഡൊമൈനും ബിസിനസ്സ് ഉടമയുടെ പേരിൽ ആയിരിക്കണം.'), ('A', 'A', 'അല്ലെങ്കിൽ പിന്നീട് എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'wide', 'ആക്സസ് ഇല്ലെങ്കിൽ ഭാവിയിൽ ഐറ്റങ്ങളോ വിലയോ മാറ്റാൻ ബുദ്ധിമുട്ടാകും.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ ഈ വിവരങ്ങൾ ഡെവലപ്പറുമായി സംസാരിച്ച് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഇക്കാര്യം ശ്രദ്ധിച്ച് തന്നെ മുന്നോട്ട് പോകാം.')],
 'അഡ്മിൻ ആക്സസ് നിങ്ങളുടെ\nകൈകളിൽ തന്നെ സൂക്ഷിക്കൂ!', topics.CTAS['qr'][0], theme='new',
 cap_ml='ഡിജിറ്റൽ മെനുവും വെബ്സൈറ്റും ചെയ്യുമ്പോൾ അഡ്മിൻ ആക്സസ് ഉടമയുടെ പേരിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കുക. ഇത് ഭാവിയിലെ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും. നിങ്ങളുടെ സിസ്റ്റത്തിന്റെ ആക്സസ് നിങ്ങളുടെ പക്കൽ ഉണ്ടോ?',
 cap_en="Ensure admin access and domains are registered in the owner's name when creating digital menus. This avoids future hassle. Do you have full access to your system?",
 cap_mg='Digital menu-vum website-um cheyyumbol admin access udamayude peril thanneയാണെന്ന് urappaakkuka. Ungalude system-inte access ungalude pakkal undo?')

