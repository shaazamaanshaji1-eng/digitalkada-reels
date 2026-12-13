# book: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd055', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേയിൽ സ്ലോട്ട് റിസർവേഷൻ എങ്ങനെ?', [('A', 'wide', 'ജെയ്സൺ, തമിഴ്, മലയാളം, ഇംഗ്ലീഷ്... എല്ലാവരും വ്യത്യസ്ത രീതിയിൽ ബുക്ക് ചെയ്യുന്നു.'), ('V', 'V', 'നീതൂ, അതെ, എങ്ങനെ ഒരേ സ്ലോട്ടിൽ ഇരട്ട ബുക്കിംഗ് ഒഴിവാക്കാം?'), ('A', 'A', 'ഒരേ ഓൺലൈൻ ഡാഷ്ബോർഡിൽ എല്ലാ ബുക്കിംഗുകളും കാണിക്കുക.'), ('V', 'wide', 'കോൺഫ്ലിക്റ്റുകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കുന്നു.')],
 'ഇരട്ട ബുക്കിംഗ്\nഒഴിവാക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഹോംസ്റ്റേ ബിസിനസിൽ ഇരട്ട ബുക്കിംഗ് പ്രശ്നം പരിഹരിക്കാൻ ഒരേ ഡാഷ്ബോർഡിൽ എല്ലാ ബുക്കിംഗുകളും മാനേജ് ചെയ്യുക. നിങ്ങളുടെ ഹോംസ്റ്റേ ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Fix double-booking in homestay business by managing all bookings in one dashboard. Does your homestay do this?',
 cap_mg='Fix double-booking in homestay biz by managing all bookings in one dashboard. Does your homestay do this?')

duo('bkd058', 'salon', 'A', 'home', 'സലൂണിൽ ബുക്കിംഗ് ഓട്ടോമാറ്റിക് വേണോ?', [('A', 'wide', 'അരുണേ, ഫോണിൽ ബുക്കിംഗ് എടുക്കുമ്പോൾ ലെറ്റർ മണിക്കൂറുകൾ കഴിഞ്ഞാലും ഷെഡ്യൂൾ ചെയ്യാൻ സാധിക്കില്ല.'), ('V', 'V', 'സ്നേഹേ, അതെ, എന്താണ് പരിഹാരം?'), ('A', 'A', '24/7 ഓൺലൈൻ ബുക്കിംഗ് ഓപ്ഷൻ നൽകുക.'), ('V', 'wide', 'കസ്റ്റമർക്ക് എപ്പോൾ വേണമെങ്കിലും ബുക്ക് ചെയ്യാൻ സാധിക്കും.')],
 'എപ്പോൾ വേണമെങ്കിലും\nബുക്ക് ചെയ്യാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂൺ ബിസിനസിൽ 24/7 ഓൺലൈൻ ബുക്കിംഗ് ഓപ്ഷൻ നൽകുന്നത് കസ്റ്റമർ കൺവേണിയൻസ് വർധിപ്പിക്കുന്നു. നിങ്ങളുടെ സലൂണിൽ ഇത് ലഭ്യമാണോ? ഈ റീൽ സലൂൺ ബിസിനസ് തുടങ്ങാൻ പോകുന്ന ബന്ധുവിന് അയക്കൂ.',
 cap_en='Offering 24/7 online booking in salon business increases customer convenience. Is this available in your salon? Send this reel to a relative starting a salon.',
 cap_mg='Offering 24/7 online booking in salon biz increases convenience. Is this in your salon? Send this reel to a relative starting a salon.')

