# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd092', 'restaurant', 'B', 'shop', 'ഡിഷ് മാറ്റുമ്പോൾ മെനു മാറ്റണോ?', [('A', 'wide', 'സുരേഷേ, റെസ്റ്റോറന്റിൽ പുതിയ വിഭവങ്ങൾ വരുമ്പോൾ മെനു കാർഡ് മാറ്റേണ്ടി വരുമല്ലോ?'), ('V', 'V', 'ബിനൂ, ക്യൂആർ മെനു ഉണ്ടെങ്കിൽ പ്രിന്റ് മാറ്റാതെ തന്നെ നിരക്കും വിഭവങ്ങളും ഫോണിൽ മാറ്റാം.'), ('A', 'A', 'അപ്പോൾ പ്രിന്റിംഗ് ചിലവ് ഒഴിവാക്കാൻ ഇത് സഹായിക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും! കടയിലെ മേശയിൽ ഒറ്റ തവണ ക്യൂആർ വെച്ചാൽ മതിയാകും.'), ('V', 'V', 'സ്റ്റോക്ക് തീർന്ന വിഭവങ്ങൾ വേഗത്തിൽ ഹൈഡ് ചെയ്യാനും ഇതിൽ കഴിയും.'), ('A', 'wide', 'എന്നാൽ പുതിയ മെനു ഡിസൈൻ ഉടൻ ക്യൂആറിലേക്ക് മാറ്റാം!')],
 'ഡിഷ് മാറ്റിയാലും\nമെനു പ്രിന്റ് വേണ്ട', topics.CTAS['qr'][0], theme='faq',
 cap_ml='റെസ്റ്റോറന്റ് മെനു കാർഡുകൾ ഇടയ്ക്കിടെ പ്രിന്റ് ചെയ്ത് പണം കളയേണ്ടതില്ല. ക്യൂആർ മെനു ഉണ്ടെങ്കിൽ ഫോണിലൂടെ കാര്യങ്ങൾ എളുപ്പത്തിൽ അപ്ഡേറ്റ് ചെയ്യാം. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='No need to reprint menu cards every time you change dishes. A QR menu lets you update items instantly. Want to set this up for your restaurant?',
 cap_mg='Restaurant menu cards idaykkide print cheythu panam kalayenda. QR menu undenkil phoniloode karyangal eluppathil update cheyyam. Kooduthal ariyan agrahamundo?')

duo('qrt098', 'restaurant', 'B', 'shop', '3 കാര്യം: ക്യൂആർ മെനു ചെയ്യുമ്പോൾ', [('A', 'wide', 'സുരേഷേ, റെസ്റ്റോറന്റിലേക്ക് ഒരു ക്യൂആർ മെനു ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം, ആപ്പുകൾ ഒന്നും ഇല്ലാതെ ഫോൺ ബ്രൗസറിൽ ഓപ്പൺ ആകുന്ന രീതിയിലാകണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'രണ്ടാമത്, വിഭവങ്ങൾ പെട്ടെന്ന് അപ്ഡേറ്റ് ചെയ്യാനുള്ള ഓപ്ഷൻ വേണം.'), ('V', 'V', 'മൂന്നാമതായി, വിഭവങ്ങൾ കാണുന്നതിനൊപ്പം ഓർഡർ ചെയ്യാനും സൗകര്യമുണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെച്ച് ഞാൻ പുതിയ ക്യൂആർ പ്ലാൻ ചെയ്യാം!')],
 'ക്യൂആർ മെനുവിൽ\nഈ 3 കാര്യങ്ങൾ', topics.CTAS['qr'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ ഒരു ക്യൂആർ മെനു കൊടുക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ നിർബന്ധമായും ശ്രദ്ധിക്കുക. വിഭവങ്ങൾ അപ്ഡേറ്റ് ചെയ്യാനും ഓർഡർ എടുക്കാനും എളുപ്പമുള്ള സിസ്റ്റം തിരഞ്ഞെടുക്കൂ. ചോദ്യങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Keep these 3 essential points in mind before setting up a QR menu for your restaurant. Make updating and ordering super simple. Got questions? Ask away!',
 cap_mg='Ningalude restaurant-il oru QR menu kodukkumbol ee 3 karyangal nirbandhamayum shraddhikkuka. Vibhavangal update cheyyanum order edukkanum eluppamulla system thiranjedukkoo. Chodyangal thaazhe chodikkoo.')

