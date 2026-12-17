# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd104', 'restaurant', 'B', 'office', 'മെനു കാർഡ് ഇടയ്ക്കിടെ \nപ്രിന്റ് ചെയ്യുന്നത് ഒഴിവാക്കണോ?', [('A', 'wide', 'രാഹുലേ, റെസ്റ്റോറന്റിലെ മെനു കാർഡ് ഓരോ തവണ മാറ്റുമ്പോഴും പ്രിന്റ് എടുക്കാൻ വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, അതിന് ടേബിളിൽ ഒരു ക്യൂആർ കോഡ് വെച്ചാൽ പോരേ?'), ('A', 'A', 'അത് വെച്ചാൽ എങ്ങനെയാണ് ഗുണം കിട്ടുക?'), ('V', 'wide', 'ക്യൂആർ സ്കാൻ ചെയ്താൽ കസ്റ്റമർക്ക് ഫോണിൽ തന്നെ മെനു കാണാൻ സാധിക്കും.'), ('V', 'V', 'വിഭവങ്ങൾ കൂട്ടുമ്പോഴോ മാറ്റുമ്പോഴോ പ്രിന്റിംഗ് ഒഴിവാക്കി ഓൺലൈനിൽ മാത്രം മാറ്റിയാൽ മതി.'), ('A', 'wide', 'അപ്പോൾ ഇനി മുതൽ ഡിജിറ്റൽ മെനുവിലേക്ക് മാറാം.')],
 'ഡിജിറ്റൽ മെനു വഴി \nപ്രിന്റിംഗ് ലാഭിക്കാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='റെസ്റ്റോറന്റിലെ മെനു കാർഡുകൾ ഇടയ്ക്കിടെ പ്രിന്റ് ചെയ്ത് മടുത്തോ? ക്യൂആർ മെനു ഉപയോഗിച്ച് ഇത് ലളിതമാക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Tired of reprinting restaurant menu cards? Switch to QR menus for a smarter way to manage your food list. Want to know more?',
 cap_mg='Restaurantile menu card print cheythu madutho? QR menu upayogichu ithu simple aakkam. Ithine kurichu kooduthal ariyanamo?')

duo('qrd107', 'bakery', 'A', 'teashop', 'ബേക്കറിയിൽ ക്യൂആർ കാറ്റലോഗ് \nഎങ്ങനെ ഉപയോഗിക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, ബേക്കറിയിലെ കേക്കുകളും സ്നാക്സും കാണിക്കാൻ ഓരോ തവണയും ഫോൺ കൊടുക്കേണ്ടി വരുന്നു.'), ('V', 'V', 'അനൂ, ഒരു ക്യൂആർ കോഡ് ടേബിളിൽ വെച്ചാൽ കസ്റ്റമർക്ക് തന്നെ നോക്കാമല്ലോ.'), ('A', 'A', 'അതിൽ എല്ലാ ഐറ്റവും ചേർക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, സ്പെഷ്യൽ കേക്കുകളുടെ ഫോട്ടോയും വിവരങ്ങളും ഇതിൽ നൽകാം.'), ('V', 'V', 'കസ്റ്റമർക്ക് വെയിറ്റ് ചെയ്യാതെ തന്നെ ഇഷ്ടമുള്ളത് തിരഞ്ഞെടുക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് കസ്റ്റമർക്കും നമുക്കും ഒരുപോലെ ലാഭമാണ്.')],
 'ഡിജിറ്റൽ ഡിസ്പ്ലേ വഴി \nസമയം ലാഭിക്കാം', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ബേക്കറിയിലെ വിഭവങ്ങൾ ആകർഷകമായി കാണിക്കാൻ ക്യൂആർ കാറ്റലോഗ് ഉപയോഗിക്കാം. കസ്റ്റമർ സർവീസ് മെച്ചപ്പെടുത്താം. മെസ്സേജ് അയക്കൂ.',
 cap_en='Use QR catalogues to display your bakery items attractively. Improve customer service today. Send a message.',
 cap_mg='Bakery-ile vibhavangal aakarshakamayi kaanan QR catalogue upayogikkam. Customer service mechappedutham. Message ayakkoo.')

duo('qrt109', 'cafe', 'B', 'canteen', '3 കാര്യം: ക്യൂആർ മെനു \nതുടങ്ങുന്നവർ അറിയാൻ', [('A', 'wide', 'അമലേ, പുതിയ കഫേയിൽ ക്യൂആർ മെനു വെക്കുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ആതിരേ, ആദ്യമായി, മെനുവിലെ ഫോട്ടോകൾ നല്ല ക്വാളിറ്റിയുള്ളതായിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഫോണിൽ മെനു വളരെ വേഗത്തിൽ ലോഡ് ആകുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, മെനുവിൽ മാറ്റം വരുത്താൻ എളുപ്പമുള്ള പ്ലാറ്റ്\u200cഫോം തിരഞ്ഞെടുക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ നല്ലൊരു ഡിജിറ്റൽ മെനു സെറ്റ് ചെയ്യാം.')],
 'പുതിയ കട തുടങ്ങുന്ന \nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['qr'][0], theme='tip',
 cap_ml='പുതിയ കഫേ തുടങ്ങുന്നവർക്ക് ഡിജിറ്റൽ മെനു ഒരുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഈ അറിവ് ഉപകാരപ്പെടുമെങ്കിൽ ഷെയർ ചെയ്യൂ.',
 cap_en='3 important things to note when setting up a digital menu for a new cafe. Send this to a friend starting a shop.',
 cap_mg='Puthiya cafe thudangunnavar digital menu orukkumpol shradhikkenda 3 pradhana karyangal. Ithu kootukaranu ayachu kodukkoo.')

