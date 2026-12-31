# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd156', 'restaurant', 'A', 'cafe', 'ഏത് വിഭവമാണ് കൂടുതൽ\nവിൽക്കുന്നതെന്ന് അറിയാമോ?', [('A', 'wide', 'റോഷാ, റെസ്റ്റോറന്റിൽ ഏത് ഫുഡ് ആണ് ആളുകൾക്ക് കൂടുതൽ ഇഷ്ടമെന്ന് കൃത്യമായി അറിയാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ആൽവിനേ, ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിലെ ഡാറ്റ ഒരു ഡാഷ്ബോർഡിലേക്ക് മാറ്റിയാൽ മതി.'), ('A', 'A', 'അപ്പോൾ ഏറ്റവും കൂടുതൽ വിറ്റ ഐറ്റംസ് ലിസ്റ്റ് കിട്ടുമോ?'), ('V', 'wide', 'അതെ, അതുപോലെ ലാഭം കുറഞ്ഞ ഐറ്റംസ് ഒഴിവാക്കാനും ഇത് സഹായിക്കും.'), ('V', 'V', 'സമയവും ദിവസവും അനുസരിച്ച് വിൽപനയിൽ വരുന്ന മാറ്റങ്ങളും ഇതിൽ കാണാം.'), ('A', 'wide', 'ഇത് മെനു മാറ്റങ്ങൾ വരുത്താൻ വലിയ സഹായമാകും.')],
 'കസ്റ്റമർ താല്പര്യം അറിഞ്ഞ്\nമെനു ഒരുക്കാം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='റെസ്റ്റോറന്റിലെ വിൽപന വിവരങ്ങൾ വിശകലനം ചെയ്ത് മെനു മെച്ചപ്പെടുത്താം. ഡാഷ്ബോർഡ് ഉപയോഗിച്ച് ഡിമാൻഡ് തിരിച്ചറിയാം. നിങ്ങളുടെ റെസ്റ്റോറന്റിന് ഇത് വേണോ?',
 cap_en='Identify your best-selling dishes using a data dashboard. Optimize your menu based on real sales trends. Want to improve your restaurant sales?',
 cap_mg='Restaurant-ile vilpana vivarangal vishakalanam cheythu menu mechappeduthaam. Dashboard upayogichu demand thirichariyaam. Ningalude restaurant-inu ithu venamo?')

duo('dbd158', 'trader', 'A', 'teashop', 'ഡാഷ്ബോർഡ് ചെയ്യാൻ\nഎത്ര പണം വേണ്ടിവരും?', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ ബിസിനസിന് ഒരു ഡാഷ്ബോർഡ് വേണം, ഇതിന് ഒരുപാട് ചിലവ് വരുമോ?'), ('V', 'V', 'അനൂ, ഇതിന്റെ ചിലവ് പ്രധാനമായും നിങ്ങൾ നൽകുന്ന ഡാറ്റയുടെ അളവിനെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'മറ്റെന്തൊക്കെ കാര്യങ്ങളാണ് ചിലവിനെ ബാധിക്കുന്നത്?'), ('V', 'wide', 'എത്ര തരം റിപ്പോർട്ടുകൾ വേണം, എത്ര പ്ലാറ്റ്ഫോമുകളുമായി കണക്ട് ചെയ്യണം എന്നതും നോക്കണം.'), ('V', 'V', 'ഓരോ ബിസിനസിന്റെയും ആവശ്യങ്ങൾ വ്യത്യസ്തമായതുകൊണ്ട് കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'ശരിയാണ്, എന്റെ ആവശ്യം എന്താണെന്ന് ആദ്യം തീരുമാനിക്കണം.')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച്\nഡാഷ്ബോർഡ് ഒരുക്കാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='ഒരു ബിസിനസ് ഡാഷ്ബോർഡ് നിർമ്മിക്കുന്നതിനുള്ള ചിലവ് പല ഘടകങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു. നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് ഇത് മാറ്റം വരാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='The cost of a business dashboard depends on data complexity and required features. Plan your requirements before starting. Message us for more details.',
 cap_mg='Oru business dashboard nirmikkunnathulla chilavu pala ghadakangale aashrayichirikkunnu. Ningalude aavashyangalkkanusarichu ithu maattam varaam. Kooduthal ariyan message cheyyoo.')

