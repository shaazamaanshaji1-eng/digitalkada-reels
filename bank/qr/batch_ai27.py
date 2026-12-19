# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd137', 'restaurant', 'B', 'canteen', 'ആപ്പുകൾ ഇൻസ്റ്റാൾ ചെയ്യാതെ\nമെനു കാണാൻ പറ്റുമോ?', [('A', 'wide', 'അമലേ, മെനു കാണാൻ കസ്റ്റമർ എന്തെങ്കിലും ആപ്പ് ഡൗൺലോഡ് ചെയ്യണോ?'), ('V', 'V', 'ആതിരേ, ഒരിക്കലുമില്ല, ഫോണിലെ ക്യാമറ ഉപയോഗിച്ച് സ്കാൻ ചെയ്താൽ മതി.'), ('A', 'A', 'നേരെ വെബ്സൈറ്റിലേക്ക് പോകുമോ?'), ('V', 'wide', 'അതെ, ഒരു ലിങ്ക് വഴി ഡിജിറ്റൽ മെനു ഓപ്പൺ ആയി വരും.'), ('V', 'V', 'ഫോണിൽ സ്റ്റോറേജ് കുറവായവർക്കും ഇത് എളുപ്പത്തിൽ ഉപയോഗിക്കാം.'), ('A', 'wide', 'അതാണ് ഇതിന്റെ വലിയ മെച്ചം.')],
 'എളുപ്പത്തിൽ മെനു\nഷെയർ ചെയ്യാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='കസ്റ്റമർക്ക് ഒരു ബുദ്ധിമുട്ടും ഇല്ലാതെ മെനു കാണാൻ ക്യൂആർ കോഡ് സഹായിക്കും. വെബ്സൈറ്റ് വഴി ഇത് പ്രവർത്തിക്കും. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='QR codes help customers view the menu without any hassle. It works through a website. Comment for more details.',
 cap_mg='Customerkku oru budhimuttum illaathe menu kaanaan QR code sahaayikkum. Website vazhi ithu pravarthikkum. Kooduthal ariyan comment cheyyoo.')
