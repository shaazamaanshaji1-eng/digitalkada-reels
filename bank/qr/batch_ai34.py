# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd161', 'restaurant', 'A', 'shop', 'ക്യൂആർ മെനു ഉണ്ടാക്കാൻ ചിലവ് കൂടുമോ?', [('A', 'wide', 'സുരേഷേ, മെനു കാർഡ് മാറ്റി ക്യൂആർ ആക്കാൻ വലിയ ചെലവ് വരുമോ?'), ('V', 'V', 'ബിനൂ, ചെയ്യുന്ന ഫീച്ചറുകൾ അനുസരിച്ചാണ് ചെലവ് നിശ്ചയിക്കുന്നത്.'), ('A', 'A', 'അതായത് വെറുതെ കാണിച്ചാൽ പോരേ?'), ('V', 'wide', 'മെനു കാണുക മാത്രം ചെയ്യാൻ ചെറിയ ഡിസൈൻ മതി.'), ('V', 'V', 'എന്നാൽ നേരെ ഓർഡർ ചെയ്യണം എങ്കിൽ ചിലവ് വ്യത്യാസപ്പെടും.'), ('A', 'wide', 'എന്തൊക്കെ ഫീച്ചർ വേണമെന്ന് ആദ്യം തീരുമാനിക്കാം.')],
 'ഫീച്ചറുകൾ കണ്ടുപിടിച്ച്\nമെനു ഡിസൈൻ ചെയ്യൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='റെസ്റ്റോറന്റിൽ ക്യൂആർ മെനു വെക്കുമ്പോൾ ഫീച്ചറുകൾ മുൻകൂട്ടി തീരുമാനിക്കാം. സാധാരണ മെനു കാണിക്കുന്നതും അതിൽ നിന്ന് ഓർഡർ എടുക്കുന്നതും വെവ്വേറെ രീതിയിലാണ്. കൂടുതൽ അറിയാൻ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Learn how features affect the setup of a QR menu for restaurants. Decide whether you just need a menu display or full ordering system. What are your main menu software requirements?',
 cap_mg='Restaurant-il QR menu set ചെയ്യുമ്പോൾ ഫീച്ചറുകൾ മുൻകൂട്ടി തീരുമാനിക്കാം. menu കാണിക്കുന്നതും അതിൽ നിന്ന് order എടുക്കുന്നതും വെവ്വേറെ രീതിയിലാണ്. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?')

duo('qrd164', 'bakery', 'A', 'shop', 'ക്യൂആർ സ്കാൻ ചെയ്ത് വാട്സ്ആപ്പ് ഓർഡറോ?', [('A', 'wide', 'സുരേഷേ, ബേക്കറിയിലെ ലിസ്റ്റിൽ നിന്ന് വാട്സ്ആപ്പിലേക്ക് ഓർഡർ വരുത്താമോ?'), ('V', 'V', 'ബിനൂ, ക്യൂആർ കാറ്റലോഗ് വഴി വാട്സ്ആപ്പിലേക്ക് മെസ്സേജ് അയക്കാം.'), ('A', 'A', 'മെസ്സേജിൽ ഓർഡർ വിവരങ്ങൾ കാണുമോ?'), ('V', 'wide', 'കസ്റ്റമർ തിരഞ്ഞെടുത്ത കേക്കുകളും എണ്ണവും കാണാം.'), ('V', 'V', 'കടയിലെ ജീവനക്കാർക്ക് ഓർഡർ എടുക്കാൻ എളുപ്പമാകും.'), ('A', 'wide', 'എന്നാൽ ഇത് കടയിൽ ഉടൻ സെറ്റ് ചെയ്യാം.')],
 'ക്യൂആർ വാട്സ്ആപ്പ് വഴി\nഓർഡറുകൾ വേഗത്തിലാക്കൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ബേക്കറി ഐറ്റങ്ങൾ തിരഞ്ഞെടുത്ത് നേരിട്ട് വാട്സ്ആപ്പിലേക്ക് ഓർഡർ മെസ്സേജ് അയക്കാൻ ക്യൂആർ സംവിധാനത്തിന് കഴിയും. ഇതിൽ എത്ര വിഭവങ്ങൾ കാണിക്കണം എന്ന് ആവശ്യാനുസരണം തീരുമാനിക്കാം. നിങ്ങളുടെ ചിന്തകൾ പങ്കുവെക്കൂ.',
 cap_en='Allow bakery customers to choose items and trigger a structured WhatsApp order message via QR code. Features can be customized per project. What is your current ordering process?',
 cap_mg='Bakery items തിരഞ്ഞെടുത്ത് നേരിട്ട് WhatsApp-ലേക്ക് order message അയക്കാൻ QR സംവിധാനത്തിന് കഴിയും. ഇതിൽ എത്ര items കാണിക്കണം എന്ന് തീരുമാനിക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?')

duo('qrt166', 'restaurant', 'B', 'hotellobby', '3 കാര്യം: ക്യൂആർ ചെയ്യും മുൻപ്', [('A', 'wide', 'ജെയ്സൺ, ക്യൂആർ മെനു ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, ആദ്യം ആവശ്യമായ ഫീച്ചറുകൾ തീരുമാനിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഓർഡർ നേരിട്ട് വേണമോ എന്ന് ഉറപ്പിക്കുക.'), ('V', 'V', 'മൂന്നാമത് സുരക്ഷിതമായ ഹോസ്റ്റിങ് തിരഞ്ഞെടുക്കുക.'), ('A', 'wide', 'ഇവ മൂന്നും നോക്കി മെനു ചെയ്യാം.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്ത്\nഡിജിറ്റൽ മെനു തുടങ്ങൂ', topics.CTAS['qr'][0], theme='tip',
 cap_ml='ക്യൂആർ മെനു ഡിസൈൻ ചെയ്യുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഫീച്ചറുകളും ഹോസ്റ്റിങ് രീതിയും നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായി തിരഞ്ഞെടൂക്കൂ. സംശയങ്ങൾ കമന്റ് ചെയ്യുമല്ലോ.',
 cap_en='3 crucial factors to verify before creating a digital QR menu for your restaurant. Learn what dictates design scope and software architecture. What questions do you have?',
 cap_mg='QR menu design ചെയ്യുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. Features-ഉം hosting രീതിയും അനുയോജ്യമായി തിരഞ്ഞെടൂക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?')

