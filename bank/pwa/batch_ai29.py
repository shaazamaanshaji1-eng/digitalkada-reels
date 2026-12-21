# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd114', 'restaurant', 'B', 'teashop', 'എന്റെ റെസ്റ്റോറന്റിന് ആപ്പ് വേണോ\nപിഡബ്ല്യുഎ മാത്രം മതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, റെസ്റ്റോറന്റ് മെനു കാണിക്കാൻ സ്വന്തമായി ആപ്പ് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'അനൂ, വലിയ നോട്ടിഫിക്കേഷനോ ക്യാമറ ഫീച്ചറോ വേണമെങ്കിൽ ആപ്പ് വേണം.'), ('A', 'A', 'വെറും മെനുവും ഓർഡറിംഗും ആണെങ്കിലോ?'), ('V', 'wide', 'എങ്കിൽ പിഡബ്ല്യുഎ മതിയാകും. ഒറ്റ ലിങ്കിൽ ഫോൺ സ്ക്രീനിലേക്ക് വരും.'), ('V', 'V', 'കമ്പ്യൂട്ടറിലും ഫോണിലും ഒരേ കോഡ് കൊണ്ട് പ്രവർത്തിക്കുകയും ചെയ്യും.'), ('A', 'wide', 'വലിയ നിർമ്മാണച്ചെലവ് ഇല്ലാതെ ഇത് ചെയ്യാം അല്ലേ!')],
 'മെനുവും ഓർഡറിംഗും മാത്രം\nപിഡബ്ല്യുഎ തന്നെ ധാരാളം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='റെസ്റ്റോറന്റുകൾക്ക് ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ എന്ന് തീരുമാനിക്കാം. സിമ്പിൾ മെനു കാണിക്കാനും ഓർഡർ എടുക്കാനും പിഡബ്ല്യുഎ സഹായിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിന് ഏതാണ് വേണ്ടത്?',
 cap_en='Decide between a mobile app and PWA for your restaurant menu and ordering. Save time and development efforts with web applications. What features do your customers need?',
 cap_mg='Restaurant-nu app venamo PWA mathiyo? Menu-vum order-um maathramenkil PWA mathiyaakum. Ethaanu ningalude choice?')

duo('pwd116', 'institute', 'A', 'classroom', 'നെറ്റ് പോയാലും വെബ് പേജ്\nവർക്ക് ചെയ്യുന്ന വഴി അറിയാമോ?', [('A', 'wide', 'ആദർശേ, വിദ്യാർത്ഥികൾക്ക് നെറ്റ് ഇല്ലാത്തപ്പോഴും ക്ലാസ്സ് വിവരങ്ങൾ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, പിഡബ്ല്യുഎ സാങ്കേതികവിദ്യ ഉണ്ടെങ്കിൽ ഓഫ്ലൈനിലും പേജുകൾ തുറക്കാം.'), ('A', 'A', 'ഇന്റർനെറ്റ് ഇല്ലാതെ എങ്ങനെ വിവരങ്ങൾ കാണിക്കും?'), ('V', 'wide', 'മുമ്പ് ലോഡ് ചെയ്ത ഡാറ്റ ഫോൺ മെമ്മറിയിൽ സേവ് ചെയ്തു വെക്കും.'), ('V', 'V', 'നെറ്റ് വീണ്ടും വരുമ്പോൾ പുതിയ ഡാറ്റ താനേ അപ്ഡേറ്റ് ആകും.'), ('A', 'wide', 'പഠന വിവരങ്ങൾ ഇനി നെറ്റ് പോയാലും നഷ്ടപ്പെടില്ല!')],
 'ഓഫ്ലൈനിലും വിവരങ്ങൾ കാണാൻ\nപിഡബ്ല്യുഎ ഉപയോഗിക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലെങ്കിലും പിഡബ്ല്യുഎ വെബ്സൈറ്റുകൾ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് അറിയാം. പ്രധാന വിവരങ്ങൾ ഓഫ്ലൈനിലും കാണാൻ സാധിക്കും. നിങ്ങളുടെ വെബ്സൈറ്റിൽ ഇത് വേണോ?',
 cap_en='Learn how PWA allows basic offline access to saved pages without active internet. Keep vital information accessible anytime for users. Interested in offline web technology?',
 cap_mg='Net poyaalum web page work cheyyumo? PWA tech vazhi offline-ilum data kaanaam. Ningalude website-il ithu venamo?')

duo('pwd117', 'small_shop', 'B', 'gulfoffice', 'പുതിയ ബിസിനസ് തുടങ്ങാൻ\nആപ്പ് വേണോ പിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ പുതിയ ഷോപ്പ് തുടങ്ങുകയാണ്, ആപ്പ് ഉടൻ നിർമ്മിക്കണമെന്നുണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, ആദ്യം ഒരു പിഡബ്ല്യുഎ വെബ്സൈറ്റ് ഉണ്ടാക്കുന്നതാണ് സൗകര്യം.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ആപ്പിന് പകരം പിഡബ്ല്യുഎ നല്ലത്?'), ('V', 'wide', 'ഫോൺ സ്പെസിഫിക്കേഷനുകൾ നേരിട്ട് വേണ്ടെങ്കിൽ വെബ്സൈറ്റ് മതിയാകും.'), ('V', 'V', 'ആവശ്യങ്ങൾ വ്യക്തമാക്കിയ ശേഷം നിർമ്മാണത്തിലേക്ക് കടക്കാം.'), ('A', 'wide', 'ശരിയാണ്, ആവശ്യമുള്ള ഫീച്ചറുകൾ ആദ്യം തീരുമാനിക്കാം!')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പുതിയ ബിസിനസ്സ് ആരംഭിക്കുമ്പോൾ ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ എന്ന് തിരിച്ചറിയൂ. ബിസിനസ് ഫീച്ചറുകൾ കൃത്യമായി ആസൂത്രണം ചെയ്യുക. പുതിയ സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to launch a new business app or PWA? Identify your core features before starting development. Share this helpful tip with your friend starting a new shop!',
 cap_mg='Puthiya business thudanguna koottukaaranu app venamo PWA mathiyo? Avashyamulla features aadhayam theerumanikkaam. Ee info puthiya shop thudangunnavarkku ayachu kodukkoo.')
