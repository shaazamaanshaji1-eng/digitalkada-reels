# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd182', 'boutique', 'A', 'shop', 'ഷോപ്പിൽ ഒരു ക്യൂആർ കാറ്റലോഗ്.', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിൽ ഒരു ക്യൂആർ കാറ്റലോഗ് എങ്ങനെ തുടങ്ങാം?'), ('V', 'V', 'ബിനൂ, എല്ലാ തുണികളും ഫോണിൽ കാണിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'A', 'കസ്റ്റമർക്ക് ഇത് എളുപ്പമാണോ?'), ('V', 'wide', 'വളരെ എളുപ്പമാണ്, സ്കാൻ ചെയ്താൽ മാത്രം മതി.'), ('V', 'V', 'പുതിയ സ്റ്റോക്കുകൾ ഉടൻ തന്നെ അതിൽ ചേർക്കാം.'), ('A', 'wide', 'ഇതിന്റെ ഫീച്ചേഴ്സ് എങ്ങനെയാണ് വരുന്നത്?')],
 'സ്റ്റോക്കുകൾ ഫോണിൽ\nകാണിച്ചു കൊടുക്കാം.', topics.CTAS['qr'][0], theme='new',
 cap_ml='പുതിയ ബോട്ടിക് തുടങ്ങുന്ന അനിയന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to your younger brother starting a new boutique.',
 cap_mg='Puthiya boutique thudangunna aniyanu ayachukodukku.')
