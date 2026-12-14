# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd042', 'restaurant', 'A', 'hotellobby', 'ആപ്പുകൾ ഒന്നും ഇല്ലാതെ മെനു കാണാമോ?', [('A', 'wide', 'ജെയ്സൺ, ഫോണിൽ ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യാൻ മടിയാണോ?'), ('V', 'V', 'നീതൂ, ബ്രൗസറിൽ തന്നെ ഇത് നോക്കാൻ പറ്റുമോ?'), ('A', 'A', 'സ്കാൻ ചെയ്താൽ ഉടൻ വെബ്സൈറ്റിൽ കാണാം.'), ('V', 'wide', 'ആപ്പുകളുടെ ആവശ്യമില്ലാതെ നോക്കാം.')],
 'ആപ്പുകൾ ഒന്നും\nഡൗൺലോഡ് ചെയ്യേണ്ട', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ആപ്പുകൾ ഇൻസ്റ്റാൾ ചെയ്യാൻ മടിയുള്ള കസ്റ്റമേഴ്സ് വരുന്ന കട നടത്തുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Send this to your friend who runs a business where customers dislike apps.',
 cap_mg='Apps install cheyyan madiyulla customers varunna business nadathunna friendinu ayakku.')
