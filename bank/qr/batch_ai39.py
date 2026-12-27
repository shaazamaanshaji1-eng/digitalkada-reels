# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd185', 'boutique', 'A', 'shop', 'ഷോപ്പിൽ മുഴുവൻ ഐറ്റംസും കാട്ടാൻ ക്യൂആർ', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിൽ മുഴുവൻ ഐറ്റംസും എങ്ങനെ കാട്ടും?'), ('V', 'V', 'ബിനൂ, ഒരു ക്യൂആർ കാറ്റലോഗ് സെറ്റ് ചെയ്താൽ മതി.'), ('A', 'A', 'അത് എല്ലാ ഫോണിലും കിട്ടുമോ?'), ('V', 'wide', 'സ്കാൻ ചെയ്താൽ കസ്റ്റമർക്ക് ഫോട്ടോസ് കാണാം.'), ('V', 'V', 'വിലയും വിവരങ്ങളും ഒപ്പം മനസ്സിലാക്കാം.'), ('A', 'wide', 'ഞാനും ഇത് ഉടനെ ശരിയാക്കാം.')],
 'കടയിലെ ഐറ്റംസ് എല്ലാം\nഫോണിൽ കാണിച്ചു കൊടുക്കൂ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='ഷോപ്പിലെ എല്ലാ തുണികളും ഉൽപ്പന്നങ്ങളും ഒരു ക്യൂആർ കോഡ് വഴി കസ്റ്റമറുടെ ഫോണിൽ കാണിച്ചു കൊടുക്കാം.',
 cap_en='Showcase all boutique items directly on customer phones using a simple QR catalogue.',
 cap_mg='Shopile ella thunikalum ulpannangalum oru QR code vazhi customerude phoneil kanichu kodukkam.')
