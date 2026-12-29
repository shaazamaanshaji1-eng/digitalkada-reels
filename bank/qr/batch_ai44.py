# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd212', 'bakery', 'A', 'shop', 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'സുരേഷേ, ബേക്കറിയിൽ പുതിയ കേക്ക് ഐറ്റംസ് വരുമ്പോൾ അറിയിക്കാൻ എളുപ്പവഴിയുണ്ടോ?'), ('V', 'V', 'ബിനൂ, ഒരു ക്യൂആർ മെനു റെഡി ആക്കിയാൽ മതി, കസ്റ്റമർക്ക് എപ്പോഴും ലേറ്റസ്റ്റ് ഐറ്റംസ് കാണാം.'), ('A', 'A', 'ഇതിന് ആപ്പുകൾ ഡൗൺലോഡ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'ഒന്നും വേണ്ട, ഫോണിലെ ക്യാമറ കൊണ്ട് സ്കാൻ ചെയ്താൽ വെബ്സൈറ്റ് ലിങ്ക് വരും.'), ('V', 'V', 'നിങ്ങൾക്ക് എത്രത്തോളം ഡിജിറ്റൽ ഫീച്ചേഴ്സ് വേണം എന്നതിനനുസരിച്ചാണ് ഇത് ചെയ്യേണ്ടത്.'), ('A', 'wide', 'ഇത് പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് വലിയ സഹായമാകും.')],
 'പുതിയ ഷോപ്പ്\nതുടങ്ങുന്നവർക്കായി', topics.CTAS['qr'][0], theme='crm',
 cap_ml='പുതിയ ബേക്കറി അല്ലെങ്കിൽ ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഈ വിവരം ഉപകാരപ്പെടും. ക്യൂആർ മെനു സെറ്റ് ചെയ്താൽ ബിസിനസ് കൂടുതൽ സ്മാർട്ട് ആക്കാം. ഇത് അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='This information is useful for those starting a new bakery or shop. Make business smarter with a QR menu. Send this to them.',
 cap_mg='Puthiya bakery allenkil shop thudangunnavarkku ee vivaram upakarappedum. QR menu set cheythal business kooduthal smart aakkam. Ithu avarkku ayachu kodukkoo.')

duo('qrd213', 'restaurant', 'B', 'gulfoffice', 'ഗൾഫിലെ റെസ്റ്റോറന്റിന്\nഒരു ക്യൂആർ മെനു?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ റെസ്റ്റോറന്റിൽ ക്യൂആർ മെനു വെച്ചാൽ അവിടെ ഇല്ലാതെ മാനേജ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, പറ്റും, ഐറ്റംസും വിലയും ഒക്കെ നിങ്ങൾക്ക് എവിടെയിരുന്നും മാറ്റാൻ പറ്റും.'), ('A', 'A', 'അപ്പോൾ കടയിൽ ആരെയും ആശ്രയിക്കേണ്ടി വരില്ലല്ലോ?'), ('V', 'wide', 'ഇല്ല, കസ്റ്റമർക്ക് നേരിട്ട് വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യാനുള്ള സൗകര്യവും വെക്കാം.'), ('V', 'V', 'ഓർഡർ ചെയ്യുന്ന രീതിയും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും ഒക്കെ ഇതിന്റെ പ്ലാനിംഗിൽ വരും.'), ('A', 'wide', 'ഇതറിഞ്ഞത് നന്നായി, നാട്ടിലെ ബിസിനസ് ഇനി സ്മാർട്ട് ആക്കാം.')],
 'എവിടെയിരുന്നും കൺട്രോൾ\nചെയ്യാം മെനു ലിസ്റ്റ്', topics.CTAS['qr'][0], theme='new',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ റെസ്റ്റോറന്റ് മെനു മാനേജ് ചെയ്യണോ? ക്യൂആർ മെനു വഴി നിങ്ങൾക്ക് എവിടെയിരുന്നും കാര്യങ്ങൾ നിയന്ത്രിക്കാം. ഇതിന്റെ കൂടുതൽ വിവരങ്ങൾ വേണോ?',
 cap_en='Want to manage your restaurant menu in Kerala from the Gulf? Control everything from anywhere via QR menu. Want more details?',
 cap_mg='Gulf-ilirunnu nattile restaurant menu manage cheyyano? QR menu vazhi ningalkku evideyirunnum karyangal niyanthrikkam. Ithinte kooduthal vivarangal veno?')
