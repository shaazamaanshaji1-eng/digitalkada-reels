# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd218', 'boutique', 'A', 'shop', 'ഷോപ്പിലെ സ്റ്റോക്ക് മുഴുവൻ \n ക്യൂആർ വഴി കാണിക്കാമോ?', [('A', 'wide', 'സുരേഷേ, ബൊട്ടീക്കിൽ വരുന്നവർക്ക് എല്ലാ ഡ്രസ്സുകളും കാണിച്ചു കൊടുക്കാൻ പ്രയാസമാണ്.'), ('V', 'V', 'ബിനൂ, അതിന് ഷോപ്പിൽ ഒരു ക്യൂആർ കാറ്റലോഗ് വെക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'A', 'അതെങ്ങനെയാണ് വർക്ക് ചെയ്യുന്നത്? എല്ലാ കളക്ഷനും അതിൽ കാണുമോ?'), ('V', 'wide', 'അതെ, കസ്റ്റമർ സ്കാൻ ചെയ്താൽ ലേറ്റസ്റ്റ് ഡിസൈനുകൾ ഫോണിൽ കാണാം.'), ('V', 'V', 'ഫോട്ടോയും വിവരങ്ങളും നോക്കി അവർക്ക് ഇഷ്ടപ്പെട്ടത് സെലക്ട് ചെയ്യാം.'), ('A', 'wide', 'തിരക്കുള്ളപ്പോൾ സ്റ്റാഫിന് ഇത് വലിയ സഹായമായിരിക്കും അല്ലേ?')],
 'ലേറ്റസ്റ്റ് കളക്ഷൻ \n ക്യൂആർ കാറ്റലോഗിൽ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ബൊട്ടീക്കിലെ എല്ലാ കളക്ഷനുകളും കസ്റ്റമർക്ക് തന്നെ ഫോണിൽ കാണാൻ ക്യൂആർ കാറ്റലോഗ് സഹായിക്കും. തിരക്കുള്ള സമയത്തും കസ്റ്റമർക്ക് ഷോപ്പിംഗ് എളുപ്പമാക്കാം. ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Showcase your entire boutique collection through a QR catalogue. Customers can browse designs on their phones, making it easier during rush hours. Need a plan?',
 cap_mg='Boutique-ile ellaa collections-um QR catalogue vazhi kaanikyam. Thiraulla samayathu ithu valiya sahayamaayirikkum. Share cheyyoo.')

duo('qrd219', 'supermarket', 'A', 'office', 'എന്താണ് ക്യൂആർ മെനുവിന്റെ \n ചിലവ് തീരുമാനിക്കുന്നത്?', [('A', 'wide', 'രാഹുലേ, സൂപ്പർമാർക്കറ്റിൽ ഒരു ഡിജിറ്റൽ കാറ്റലോഗ് ചെയ്യണം, എന്തായിരിക്കും ഇതിന്റെ ചിലവ്?'), ('V', 'V', 'നേഹേ, അത് നിങ്ങളുടെ ലിസ്റ്റിലുള്ള ഐറ്റംസിന്റെ എണ്ണത്തിന് അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'ഐറ്റംസ് കൂടുന്നതനുസരിച്ച് മാറ്റം വരുമോ? വേറെ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ഓർഡർ വാട്സ്ആപ്പിൽ വേണോ അതോ ഡാഷ്ബോർഡ് വേണോ എന്നതും പ്രധാനമാണ്.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയും ഇതിന്റെ ചിലവിനെ ബാധിക്കുന്ന കാര്യങ്ങളാണ്.'), ('A', 'wide', 'അപ്പോൾ ഫീച്ചറുകൾ മാറുന്നതിനനുസരിച്ച് കാര്യങ്ങളും മാറും അല്ലേ? മനസ്സിലായി.')],
 'ഫീച്ചറുകൾ നോക്കി \n ക്യൂആർ പ്ലാൻ ചെയ്യാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ഡിജിറ്റൽ കാറ്റലോഗ് ചെയ്യുമ്പോൾ ഐറ്റംസിന്റെ എണ്ണവും ഫീച്ചറുകളും നോക്കി വേണം പ്ലാൻ ചെയ്യാൻ. നിങ്ങളുടെ ബിസിനസിന് അനുയോജ്യമായത് കണ്ടെത്താൻ ഈ വീഡിയോ സഹായിക്കും.',
 cap_en='The cost of a digital catalogue depends on the number of items and required features like WhatsApp ordering. Plan your features before starting the project.',
 cap_mg='Digital catalogue cheyyumpol items-um features-um nokki venam plan cheyyaan. Ningalude business-inu ethonnu nallathennu chindikkuka.')
