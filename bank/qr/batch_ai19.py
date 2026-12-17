# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd099', 'restaurant', 'B', 'shop', 'മെനുവിൽ മാറ്റം വരുത്തുമ്പോൾ \n വീണ്ടും പ്രിന്റ് ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, റെസ്റ്റോറന്റിൽ ഓരോ തവണ ഡിഷ് മാറ്റുമ്പോഴും മെനു കാർഡ് പ്രിന്റ് ചെയ്യാൻ മടുത്തു.'), ('V', 'V', 'ബിനൂ, അതിന് എല്ലാ തവണയും പ്രിന്റ് ചെയ്യേണ്ട കാര്യമില്ലല്ലോ.'), ('A', 'A', 'പിന്നെ കസ്റ്റമർ എങ്ങനെ പുതിയ ഐറ്റംസ് അറിയും?'), ('V', 'wide', 'ടേബിളിൽ ഒരു ക്യൂആർ കോഡ് വെച്ചാൽ മതി, കസ്റ്റമർക്ക് ഫോണിൽ മെനു കാണാം.'), ('V', 'V', 'നിങ്ങൾക്ക് ഫോണിലൂടെ തന്നെ ഐറ്റംസും പൈസയും എപ്പോൾ വേണമെങ്കിലും മാറ്റാം.'), ('A', 'wide', 'അപ്പോൾ പഴയ മെനു കാർഡുകൾ കളയേണ്ടി വരില്ലല്ലേ, ഇത് കൊള്ളാം.')],
 'മെനു മാറ്റാൻ \n ക്യൂആർ മതി', topics.CTAS['qr'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ മെനു കാർഡ് ഇടയ്ക്കിടെ പ്രിന്റ് ചെയ്ത് ബുദ്ധിമുട്ടുകയാണോ? ക്യൂആർ മെനുവിലേക്ക് മാറുന്നതിനെക്കുറിച്ച് അറിയേണ്ട കാര്യങ്ങൾ. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Tired of reprinting menu cards for your restaurant? Learn how a QR menu can simplify your updates. Message us to know more.',
 cap_mg='Menu card veendum print cheyyan madutho? QR menu engane sahayikkum ennu nokku. Kooduthal ariyan message cheyyu.')

duo('qrd101', 'boutique', 'A', 'office', 'ബോട്ടീക്കിൽ ഒരു \n ക്യൂആർ കാറ്റലോഗ് എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബോട്ടീക്കിൽ വരുന്നവർക്ക് എല്ലാ ഡ്രസ്സുകളും കാണിക്കാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നേഹേ, ഷോപ്പിൽ ഒരു ക്യൂആർ കാറ്റലോഗ് വെച്ചാൽ ഈ പ്രശ്നം മാറുമല്ലോ.'), ('A', 'A', 'അതെങ്ങനെയാണ് വർക്ക് ചെയ്യുന്നത്?'), ('V', 'wide', 'കസ്റ്റമർ ആ കോഡ് സ്കാൻ ചെയ്താൽ നിങ്ങളുടെ കളക്ഷൻസ് മുഴുവൻ അവരുടെ ഫോണിൽ കാണാം.'), ('V', 'V', 'സ്റ്റോക്കിലുള്ള ഡ്രസ്സുകൾ മാത്രം അതിൽ കാണിക്കാൻ സാധിക്കും.'), ('A', 'wide', 'അപ്പോൾ സെയിൽസ്മാന്റെ സഹായം ഇല്ലാതെ തന്നെ അവർക്ക് സെലക്ട് ചെയ്യാമല്ലേ.')],
 'സ്കാൻ ചെയ്താൽ \n കളക്ഷൻസ് കാണാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='ബോട്ടീക്കിലെ തിരക്ക് കുറയ്ക്കാനും കസ്റ്റമേഴ്സിന് കളക്ഷൻസ് എളുപ്പത്തിൽ കാണിക്കാനും ക്യൂആർ കാറ്റലോഗ് സഹായിക്കും. കേരളത്തിലെ ബിസിനസുകാർക്ക് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Showcase your boutique collections easily with a QR catalogue. A smart way for Kerala business owners to manage customer flow.',
 cap_mg='Boutique-il ella dressum kanikkan prayasamaano? QR catalogue engane upayogikkam ennu nokku.')

duo('qrd102', 'supermarket', 'A', 'canteen', 'സൂപ്പർമാർക്കറ്റിലെ തിരക്ക് \n ക്യൂആർ വഴി കുറയ്ക്കാമോ?', [('A', 'wide', 'അമലേ, സൂപ്പർമാർക്കറ്റിൽ സാധനങ്ങൾ എവിടെയാണെന്ന് ചോദിച്ചു കസ്റ്റമേഴ്സ് തിരക്ക് കൂട്ടുന്നു.'), ('V', 'V', 'ആതിരേ, എങ്കിൽ ഓരോ സെക്ഷനിലും ആ പ്രോഡക്റ്റുകളുടെ ലിസ്റ്റ് ഉള്ള ക്യൂആർ വെക്കൂ.'), ('A', 'A', 'അത് കസ്റ്റമർക്ക് എങ്ങനെ ഗുണപ്പെടും?'), ('V', 'wide', 'ഫോണിൽ സ്കാൻ ചെയ്താൽ ആ സെക്ഷനിലെ ഐറ്റംസും പൈസയും അവർക്ക് തന്നെ നോക്കാം.'), ('V', 'V', 'നിങ്ങളുടെ ഓരോ പ്രോഡക്റ്റും അവർക്ക് ഫോണിൽ ലിസ്റ്റ് ആയി കാണാൻ പറ്റും.'), ('A', 'wide', 'അപ്പോൾ സ്റ്റാഫിനോട് ചോദിക്കാതെ തന്നെ അവർക്ക് ഷോപ്പിംഗ് നടത്താം.')],
 'തിരക്ക് കുറയ്ക്കാൻ \n സ്മാർട്ട് കാറ്റലോഗ്', topics.CTAS['qr'][0], theme='crm',
 cap_ml='സൂപ്പർമാർക്കറ്റിലെ കസ്റ്റമേഴ്സിന് സാധനങ്ങൾ കണ്ടെത്താൻ ക്യൂആർ കാറ്റലോഗ് ഒരു മികച്ച വഴിയാണ്. നിങ്ങളുടെ ബിസിനസ് സ്മാർട്ട് ആക്കൂ.',
 cap_en='Reduce supermarket rush with smart QR catalogues. Help customers find products easily on their phones.',
 cap_mg='Supermarket-ile thirakku kuraykkan QR catalogue sahayikkumo? Business smart aakkan ee video kanu.')

duo('qrd103', 'bakery', 'B', 'teashop', 'ക്യൂആർ മെനു ചെയ്യാൻ \n വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ബേക്കറിയിൽ ഒരു ക്യൂആർ മെനു വെക്കാൻ വലിയ വെബ്സൈറ്റ് ഒക്കെ വേണോ?'), ('V', 'V', 'അനൂ, വലിയ വെബ്സൈറ്റ് വേണ്ട, ഒരു സിംപിൾ ഓൺലൈൻ ലിങ്ക് മാത്രം മതി.'), ('A', 'A', 'അതിൽ പടങ്ങൾ കാണിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ ഐറ്റത്തിന്റെയും ഫോട്ടോയും ഡിസ്ക്രിപ്ഷനും നൽകാം.'), ('V', 'V', 'കസ്റ്റമർക്ക് ഫോണിൽ ഒരു ആപ്പ് പോലെ തന്നെ ഇത് ഉപയോഗിക്കാൻ തോന്നും.'), ('A', 'wide', 'എന്നാൽ ഇത് തുടങ്ങാൻ അധികം സമയം എടുക്കില്ലല്ലോ, ഞാൻ ഇപ്പൊ തന്നെ നോക്കാം.')],
 'സിംപിൾ ലിങ്ക് \n മതിയാകും', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ മെനു തുടങ്ങാൻ വലിയ വെബ്സൈറ്റുകളുടെ ആവശ്യമില്ല. ഒരു സിംപിൾ ലിങ്ക് വഴി നിങ്ങളുടെ മെനു ഓൺലൈൻ ആക്കാം. ഷെയർ ചെയ്യൂ.',
 cap_en="You don't need a complex website for a QR menu. A simple link can host your digital menu effectively. Share this tip.",
 cap_mg='QR menu thudangan valiya website veno? Simple link vazhi ithu saadhyamaanu. Ithu share cheyyu.')
