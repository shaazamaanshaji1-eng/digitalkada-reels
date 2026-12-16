# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd080', 'restaurant', 'B', 'office', 'മെനു കാർഡ് വീണ്ടും\nപ്രിന്റ് ചെയ്യാൻ മടുത്തെങ്കിൽ?', [('A', 'wide', 'രാഹുലേ, ഹോട്ടലിൽ ഓരോ തവണ ഐറ്റംസ് കൂട്ടുമ്പോഴും മെനു കാർഡ് വീണ്ടും അടിക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'നേഹേ, എന്നാൽ പിന്നെ ഒരു ക്യൂആർ മെനു ആലോചിച്ചു കൂടെ, ഇത് വലിയ ആശ്വാസമാണ്.'), ('A', 'A', 'അതാകുമ്പോൾ ഓരോ തവണയും പ്രിന്റ് എടുക്കേണ്ടി വരില്ലേ?'), ('V', 'wide', 'ഒരിക്കലുമില്ല, വെബ്സൈറ്റിൽ മാറ്റം വരുത്തിയാൽ കസ്റ്റമർ കാണുന്ന മെനു ഉടനെ മാറും.'), ('V', 'V', 'ഇതിനായി കസ്റ്റമർ ഫോണിൽ ആപ്പുകൾ ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ട ആവശ്യവുമില്ല.'), ('A', 'wide', 'അപ്പോൾ മേശപ്പുറത്ത് ആ പഴയ കാർഡുകൾക്ക് പകരം ഒരു കോഡ് വെച്ചാൽ മതിയല്ലോ.')],
 'മാറ്റങ്ങൾ വരുത്താൻ\nഎളുപ്പമാക്കാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ പുതിയ വിഭവങ്ങൾ വരുമ്പോൾ മെനു കാർഡ് വീണ്ടും പ്രിന്റ് ചെയ്യേണ്ടി വരുന്നുണ്ടോ? ഒരു ക്യൂആർ മെനു സെറ്റ് ചെയ്താൽ എപ്പോൾ വേണമെങ്കിലും വിഭവങ്ങളും അവയുടെ വിവരങ്ങളും മാറ്റാൻ സാധിക്കും. വെബ്സൈറ്റ് വഴിയുള്ള ഈ മാറ്റങ്ങൾ കസ്റ്റമർ ഉടൻ തന്നെ കാണും. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Tired of reprinting menu cards for your restaurant? A QR menu allows you to update items and details instantly on your website without any physical printing. Customers can view everything by just scanning the code. Want to know how this works for your business?',
 cap_mg='Restaurantil menu card veendum print cheyyan madutho? QR menu set cheythal eppol venamenkilum items mattam. Website vazhi ulla ee matangal customer udane kanum. Kooduthal ariyan agrahamundo?')

duo('qrd083', 'bakery', 'A', 'teashop', 'ബേക്കറിയിൽ ഐറ്റംസ്\nകാണിക്കാൻ ക്യൂആർ മതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, ബേക്കറിയിലെ കേക്കുകളും മറ്റും കസ്റ്റമർക്ക് ഫോണിൽ കാണാൻ എന്താണ് വഴി?'), ('V', 'V', 'അനൂ, കൗണ്ടറിൽ ഒരു ക്യൂആർ കോഡ് വെച്ചാൽ മതി, സ്കാൻ ചെയ്താൽ എല്ലാ ഫോട്ടോയും കാണാം.'), ('A', 'A', 'അപ്പോൾ അവർക്ക് ഇഷ്ടമുള്ളത് നോക്കി ഓർഡർ ചെയ്യാമല്ലോ.'), ('V', 'wide', 'അതെ, ഓരോ കേക്കിന്റെയും വിവരങ്ങളും ലഭ്യതയും അവർക്ക് സ്വയം മനസ്സിലാക്കാം.'), ('V', 'V', 'ഇത് സെയിൽസ് ടീമിന്റെ ജോലി ഭാരം കുറയ്ക്കാനും സഹായിക്കും.'), ('A', 'wide', 'ഇത് പുതിയ രീതിയാണല്ലോ, കസ്റ്റമർക്കും നല്ലൊരു മാറ്റമായിരിക്കും.')],
 'പുതിയ രീതിയിൽ\nബിസിനസ് ചെയ്യാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='ബേക്കറിയിലെ സ്പെഷ്യൽ ഐറ്റംസും കേക്കുകളും കസ്റ്റമർക്ക് വേഗത്തിൽ കാണിച്ചു കൊടുക്കാൻ ക്യൂആർ കോഡ് സഹായിക്കും. തിരക്കുള്ള സമയങ്ങളിൽ കസ്റ്റമർക്ക് സ്വയം കാര്യങ്ങൾ മനസ്സിലാക്കാൻ ഇത് ഉപകരിക്കും. ഈ മാറ്റം നിങ്ങളുടെ ഷോപ്പിലും കൊണ്ടുവരൂ.',
 cap_en="Showcase your bakery's special items and cakes easily using a QR code. It helps customers browse options even during rush hours without waiting for staff. Ready to modernize your bakery display?",
 cap_mg='Bakery-ile special items-um cakes-um customer-kku vegathil kanichu kodukkan QR code sahayikkum. Thirakkulla samayathu customer-kku swayam karyangal manassilakkan ithu upakarapedum. Ithu ningalude shop-ilum konduvaru.')

duo('qrd084', 'cafe', 'A', 'home', 'ക്യൂആർ മെനു തുടങ്ങാൻ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'അരുണേ, കഫേയിൽ ക്യൂആർ മെനു വെക്കുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, പ്രധാനമായും നിങ്ങളുടെ വെബ്സൈറ്റിലെ വിവരങ്ങൾ കൃത്യമായിരിക്കണം.'), ('A', 'A', 'ഇതൊരു സാധാരണ ഫോട്ടോ ആയി വെച്ചാൽ പോരെ?'), ('V', 'wide', 'ഫോട്ടോ ആയാൽ അതിൽ മാറ്റങ്ങൾ വരുത്താൻ പ്രയാസമാണ്, വെബ്സൈറ്റ് ആണ് നല്ലത്.'), ('V', 'V', 'കസ്റ്റമർക്ക് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുന്ന ഡിസൈൻ ആയിരിക്കണം ഇതിന്റേത്.'), ('A', 'wide', 'അപ്പോൾ കാര്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്ത് തുടങ്ങണം അല്ലെ.')],
 'ശരിയായ രീതിയിൽ\nതുടങ്ങാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ഒരു ക്യൂആർ മെനു തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ പലതുണ്ട്. വെറും ഫോട്ടോയ്ക്ക് പകരം ഒരു വെബ്സൈറ്റ് ലിങ്ക് ഉപയോഗിക്കുന്നതാണ് മാറ്റങ്ങൾ വരുത്താൻ എളുപ്പം. നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായ രീതിയിൽ ഇത് എങ്ങനെ ചെയ്യാം എന്ന് നോക്കാം. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en="There are key things to consider when starting a QR menu. Using a website link instead of just a photo makes updates much easier. Let's see how to do this correctly for your business. Share this video with a friend.",
 cap_mg='Oru QR menu thudangumpol shradhikkyenda karyangal palathundu. Verum photo-kku pakaram oru website link upayogikkunnathaanu matangal varuthan eluppam. Ithu engane cheyyam ennu nokkam. Ee video share cheyyu.')

