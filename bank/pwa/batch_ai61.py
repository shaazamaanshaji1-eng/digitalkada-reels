# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd255', 'small_shop', 'B', 'shop', 'വെബ്സൈറ്റ് ആപ്പ് പോലെ\nഫോണിൽ സേവ് ചെയ്യാമോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ ഷോപ്പിന്റെ വെബ്സൈറ്റ് കസ്റ്റമർക്ക് പ്ലേ സ്റ്റോർ ഇല്ലാതെ ഫോണിൽ വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, അതിനെയാണ് പിഡബ്ല്യുഎ എന്ന് പറയുന്നത്.'), ('A', 'A', 'അത് വെറും ഷോർട്ട് കട്ട് പോലെയാണോ അതോ ആപ്പ് പോലെ തന്നെയോ?'), ('V', 'wide', 'ബ്രൗസറിൽ നിന്ന് ഹോം സ്ക്രീനിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം, ആപ്പ് പോലെ തന്നെ ഓപ്പൺ ആകും.'), ('V', 'V', 'ഇതിന് പ്ലേ സ്റ്റോറിന്റെ അനുവാദം കാത്തുനിൽക്കേണ്ട കാര്യമില്ല, ഒറ്റ ലിങ്ക് മതി.'), ('A', 'wide', 'എന്നാൽ ഇത് കസ്റ്റമേഴ്സിന് അയച്ചു കൊടുക്കാം, അവർക്ക് എളുപ്പമാകുമല്ലോ.')],
 'ആപ്പ് പോലെ പ്രവർത്തിക്കും\nവെബ്സൈറ്റ് മതി', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിന്റെ വെബ്സൈറ്റ് ആപ്പ് പോലെ കസ്റ്റമറുടെ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാൻ സാധിക്കും. പ്ലേ സ്റ്റോറിൽ പോകാതെ തന്നെ ഇത് ചെയ്യാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Convert your shop website into an app-like experience with PWA. No Play Store required for installation. Message us to learn more.',
 cap_mg='Ningalude shop website app pole customerude phonil install cheyyaam. Play Store venda. Kooduthal ariyan message cheyyu.')

duo('pwd258', 'startup', 'A', 'home', 'സ്റ്റാർട്ടപ്പിന് ആപ്പ് വേണോ\nഅതോ പിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'അരുണേ, പുതിയ സംരംഭത്തിന് ഒരു ആപ്പ് ഉണ്ടാക്കണോ അതോ പിഡബ്ല്യുഎ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, നിങ്ങളുടെ ബിസിനസ് ഫീച്ചറുകൾ അനുസരിച്ചാണ് അത് തീരുമാനിക്കേണ്ടത്.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് അതിൽ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ക്യാമറയോ ബ്ലൂടൂത്തോ പോലുള്ള ഹെവി ഫീച്ചറുകൾ വേണമെങ്കിൽ നേറ്റീവ് ആപ്പ് ആണ് നല്ലത്.'), ('V', 'V', 'വെറും ഓർഡറുകളും വിവരങ്ങളും കാണിക്കാനാണെങ്കിൽ പിഡബ്ല്യുഎ മതിയാകും.'), ('A', 'wide', 'ശരിയാണ്, ആവശ്യമില്ലാതെ വലിയ ആപ്പ് ഉണ്ടാക്കി പണം കളയണ്ടല്ലോ.')],
 'ആവശ്യങ്ങൾ അറിഞ്ഞു\nമാത്രം തിരഞ്ഞെടുക്കുക', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾക്കനുസരിച്ചാണ് ആപ്പ് വേണോ പിഡബ്ല്യുഎ വേണോ എന്ന് തീരുമാനിക്കേണ്ടത്. ഓരോ പ്രോജക്റ്റിലും ഇത് വ്യത്യസ്തമായിരിക്കും. നിങ്ങളുടെ സംശയം ചോദിക്കൂ.',
 cap_en='Choosing between a native app and PWA depends on your business requirements. Each project is unique. Ask your doubts in the comments.',
 cap_mg='Business avashyangal anusarichaanu app veno PWA veno ennu theerumanikkendathu. Ningalude doubt chodikkoo.')

duo('pwd259', 'institute', 'A', 'classroom', 'ഒറ്റ തവണ ഡെവലപ് ചെയ്താൽ\nഎല്ലാ ഫോണിലും കിട്ടുമോ?', [('A', 'wide', 'ആദർശേ, നമ്മുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് വേണ്ടി ഒരു ആപ്പ് ചെയ്താൽ അത് ഫോണിലും കമ്പ്യൂട്ടറിലും വരുമോ?'), ('V', 'V', 'നിമ്മീ, പിഡബ്ല്യുഎ ചെയ്താൽ ഒരു കോഡ് ഉപയോഗിച്ച് തന്നെ എല്ലാ ഡിവൈസിലും റൺ ചെയ്യും.'), ('A', 'A', 'അപ്പോൾ ആൻഡ്രോയിഡിനും ഐഫോണിനും വേറെ വേറെ ചെയ്യേണ്ടേ?'), ('V', 'wide', 'വേണ്ട, ഒരു വെബ്സൈറ്റ് തന്നെ ഫോണിലും ടാബിലും കമ്പ്യൂട്ടറിലും ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'ഇത് മെയിന്റനൻസ് എളുപ്പമാക്കാനും സമയം ലാഭിക്കാനും സഹായിക്കും.'), ('A', 'wide', 'എല്ലാ പ്ലാറ്റ്ഫോമിനും ഒരേ സിസ്റ്റം വരുന്നത് നല്ലതാണ്.')],
 'എല്ലാ ഡിവൈസിലും\nഒരേ അനുഭവം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഒരു തവണ ഡെവലപ് ചെയ്യുന്നതിലൂടെ ആൻഡ്രോയിഡ്, ഐഫോൺ, കമ്പ്യൂട്ടർ എന്നിവയിൽ ഒരേപോലെ പ്രവർത്തിക്കുന്ന വെബ്സൈറ്റുകളാണ് പിഡബ്ല്യുഎ. സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും. പിഡബ്ല്യുഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Develop once and run everywhere. PWA works seamlessly on Android, iPhone, and Desktop. Save time and effort. Comment PWA for details.',
 cap_mg='Oru thavana develop cheythal Android, iPhone, Desktop ellathilum work cheyyu. Samayam labhikkan ithu nallathaanu. PWA ennu comment cheyyu.')
