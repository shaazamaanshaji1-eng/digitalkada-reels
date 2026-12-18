# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd125', 'bakery', 'A', 'canteen', 'മെനു കാണാൻ\nആപ്പുകൾ ഇൻസ്റ്റാൾ ചെയ്യണോ?', [('A', 'wide', 'അമലേ, ബേക്കറിയിൽ ക്യൂആർ മെനു വെച്ചാൽ കസ്റ്റമർ പുതിയ ആപ്പ് ഡൗൺലോഡ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'V', 'ആതിരേ, ഒരിക്കലുമില്ല, ഫോണിലെ ക്യാമറ ഉപയോഗിച്ച് സ്കാൻ ചെയ്താൽ മാത്രം മതി.'), ('A', 'A', 'അപ്പോൾ ഇത് സാധാ വെബ്സൈറ്റ് പോലെയാണോ വർക്ക് ചെയ്യുന്നത്?'), ('V', 'wide', 'അതെ, ബ്രൗസറിൽ തന്നെ മെനു ഓപ്പൺ ആകും, ആരും ഒന്നും ഡൗൺലോഡ് ചെയ്യേണ്ട.'), ('V', 'V', 'മെനുവിന്റെ സ്പീഡും സ്റ്റോറേജുമാണ് ഇത് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്.'), ('A', 'wide', 'കസ്റ്റമർക്ക് എളുപ്പത്തിൽ ഐറ്റംസ് നോക്കാൻ ഇത് ഉപകരിക്കും.')],
 'ആപ്പുകൾ വേണ്ട\nസ്കാൻ ചെയ്താൽ മതി', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ മെനു കാണാൻ കസ്റ്റമർ പുതിയ ആപ്പുകൾ ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല. സ്കാൻ ചെയ്താൽ നേരിട്ട് ബ്രൗസറിൽ കാണാം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Customers don't need to install any apps to view your QR menu. It opens directly in the browser. Message us for more details.",
 cap_mg='QR menu kaanan customer puthiya appukal onnum install cheyyenda. Scan cheythal nerittu browseril kaanaam. Kooduthal vivarangalkku message cheyyu.')
