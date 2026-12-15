# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd039', 'manufacturer', 'B', 'canteen', 'സോഫ്റ്റ്വെയർ പണിയും മുൻപ്\nപ്രോസസ് എഴുതി വെച്ചിട്ടുണ്ടോ?', [('A', 'wide', 'അമലേ, നമ്മുടെ ഫാക്ടറിക്ക് ഒരു പുതിയ ആപ്പ് വേണം, പക്ഷെ എവിടെ തുടങ്ങണം എന്ന് അറിയില്ല.'), ('V', 'V', 'ആതിരേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് ഇപ്പോൾ എങ്ങനെയാണ് നടക്കുന്നത് എന്ന് കൃത്യമായി എഴുതി വെക്കണം.'), ('A', 'A', 'അത് ഡെവലപ്പർ ചെയ്തു തരില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഓരോ സ്റ്റെപ്പിലും ആര് എന്ത് ചെയ്യുന്നു എന്ന് നിങ്ങളാണ് പറയേണ്ടത്.'), ('V', 'V', 'പ്രോസസ്സ് കൃത്യമല്ലെങ്കിൽ സോഫ്റ്റ്വെയർ കൊണ്ട് ഒരു ഗുണവും ഉണ്ടാവില്ല.'), ('A', 'wide', 'ഓഹോ, അപ്പോൾ സ്റ്റെപ്പുകൾ എഴുതിയാൽ പണി എളുപ്പമാകും അല്ലേ?')],
 'പ്രോസസ്സ് ആദ്യം\nസോഫ്റ്റ്വെയർ രണ്ടാമത്', topics.CTAS['soft'][0], theme='new',
 cap_ml='പുതിയ സോഫ്റ്റ്വെയർ പണിയാൻ പ്ലാൻ ഉണ്ടോ? അതിനു മുൻപ് നിങ്ങളുടെ ബിസിനസ് പ്രോസസ്സ് കൃത്യമായി എഴുതി തയ്യാറാക്കുക. ഇത് സമയം ലാഭിക്കാൻ സഹായിക്കും. നിങ്ങളുടെ പ്രോസസ്സ് സെറ്റ് ആണോ?',
 cap_en='Plan your business process before building software. Documentation helps developers understand your workflow better. Have you written down your steps?',
 cap_mg='Software undakkum munpu business process ezhuthi vekkuka. Ithu panni eluppamaakkum. Ningalude process ready aano?')

duo('swd041', 'institute', 'A', 'classroom', 'സ്റ്റാഫ് മാറിയാലും നിങ്ങളുടെ\nബിസിനസ് ഡാറ്റ സുരക്ഷിതമാണോ?', [('A', 'wide', 'ആദർശേ, പഴയ സ്റ്റാഫ് പോയപ്പോൾ കുറെ സ്റ്റുഡന്റ്സ് ഡാറ്റ കാണാനില്ല, ഇത് വലിയ പ്രശ്നമാകും.'), ('V', 'V', 'നിമ്മീ, ഡാറ്റ ഒരാളുടെ കയ്യിൽ മാത്രം ഇരിക്കുന്നത് കൊണ്ടാണ് ഇങ്ങനെ സംഭവിക്കുന്നത്.'), ('A', 'A', 'അതിന് എന്താണ് ഒരു വഴി?'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും ഒരു സെൻട്രൽ സിസ്റ്റത്തിൽ സേവ് ചെയ്യുന്ന വെബ് ആപ്പ് വേണം.'), ('V', 'V', 'സ്റ്റാഫ് മാറിയാലും അവർക്ക് നൽകിയ ആക്സസ് മാറ്റിയാൽ ഡാറ്റ അവിടെ തന്നെ ഉണ്ടാകും.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാം സിസ്റ്റത്തിൽ കയറ്റാൻ ശ്രദ്ധിക്കണം.')],
 'ഡാറ്റ സിസ്റ്റത്തിൽ\nബിസിനസ് സേഫിൽ', topics.CTAS['soft'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ ബിസിനസ് ഡാറ്റ നഷ്ടപ്പെടാതിരിക്കാൻ ശ്രദ്ധിക്കുക. ഒരു സെൻട്രൽ സിസ്റ്റം ഉണ്ടെങ്കിൽ എല്ലാം സുരക്ഷിതമായിരിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഡാറ്റ എവിടെയാണ് സേവ് ചെയ്യുന്നത്?',
 cap_en="Don't lose your business data when staff leave. Use a centralized system to keep everything secure. Where do you store your student or client data?",
 cap_mg='Staff maariyaal data nashtappedaathirikkan central system upayogikkuka. Ningalude business data safe aano?')

duo('swd042', 'service_business', 'A', 'hotellobby', 'കസ്റ്റം സോഫ്റ്റ്വെയർ എന്തിനാണ്\nഎന്ന് അറിയാമോ?', [('A', 'wide', 'ജെയ്സൺ, എല്ലാവരും കസ്റ്റം സോഫ്റ്റ്വെയർ എന്ന് പറയുന്നുണ്ടല്ലോ, ഇതുകൊണ്ട് ശരിക്കും ഉള്ള ഗുണം എന്താണ്?'), ('V', 'V', 'നീതൂ, നിങ്ങളുടെ ബിസിനസ് എങ്ങനെയാണോ നടക്കുന്നത്, അതിന് അനുസരിച്ച് ഇത് ഉണ്ടാക്കാം.'), ('A', 'A', 'അതായത് ബില്ലിംഗും സ്റ്റോക്കും ഒക്കെ നമുക്ക് ഇഷ്ടമുള്ള പോലെ മാറ്റാം അല്ലേ?'), ('V', 'wide', 'അതെ, അനാവശ്യ ഫീച്ചറുകൾ ഒഴിവാക്കി വേണ്ട കാര്യങ്ങൾ മാത്രം ഉൾപ്പെടുത്താം.'), ('V', 'V', 'ഓണർക്ക് വേണ്ട റിപ്പോർട്ടുകൾ കൃത്യമായി ഇതിൽ നിന്ന് ലഭിക്കുകയും ചെയ്യും.'), ('A', 'wide', 'അപ്പോൾ ബിസിനസ് മാനേജ് ചെയ്യാൻ ഇത് നല്ല എളുപ്പമായിരിക്കും.')],
 'ബിസിനസിന് അനുസരിച്ചുള്ള\nസോഫ്റ്റ്വെയർ', topics.CTAS['soft'][0], theme='new',
 cap_ml='കസ്റ്റം സോഫ്റ്റ്വെയറുകൾ ബിസിനസ് എളുപ്പമാക്കുന്നത് എങ്ങനെ? നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് മാത്രം ഫീച്ചറുകൾ സെറ്റ് ചെയ്യാം. കസ്റ്റം ടൂളുകളെ കുറിച്ച് കൂടുതൽ അറിയണ്ടേ?',
 cap_en='Why do businesses need custom software? It is built around your specific workflow, making management easier. Do you need a tool built for your business?',
 cap_mg='Custom software enthinaanu? Business manage cheyyaan ithu engane sahaayikkum? Video kandu nokku.')

duo('swd043', 'trader', 'B', 'shop', 'ഷോപ്പ് തുടങ്ങുന്നവർക്ക്\nഏത് സോഫ്റ്റ്വെയർ വേണം?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഷോപ്പ് തുടങ്ങുകയാണ്, ഏത് തരം സോഫ്റ്റ്വെയർ ആണ് എടുക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ ബില്ലിംഗും സ്റ്റോക്കും എങ്ങനെ നോക്കണം എന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'സാധാരണ കടകൾക്ക് റെഡിമെയ്ഡ് പോസ് സോഫ്റ്റ്വെയർ മതിയല്ലോ?'), ('V', 'wide', 'അതെ, ഇൻവെന്ററിയും സെയിൽസും നോക്കാൻ അത് മതിയാകും.'), ('V', 'V', 'പക്ഷെ പല ബ്രാഞ്ചുകൾ ഉണ്ടെങ്കിൽ ഒരു വെബ് ആപ്പ് നോക്കുന്നതാകും നല്ലത്.'), ('A', 'wide', 'ഈ കാര്യം ആലോചിച്ചിരുന്നില്ല, ഇത് ഉപകാരപ്പെടും.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='പുതിയ ഷോപ്പ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നവരാണോ? ഏത് തരം സോഫ്റ്റ്വെയർ വേണം എന്ന് അറിയാൻ ഈ വീഡിയോ കാണുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Starting a new shop? Learn which software fits your business needs. Send this to a friend who is planning to start a new venture.',
 cap_mg='Puthiya shop thudangunnarundo? Ee video avarkku upakaarappedum. Share this with someone starting a business.')

