# soft: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd018', 'manufacturer', 'B', 'shop', 'Ready-made software vs custom software', [('A', 'wide', 'സുരേഷേ, ഞങ്ങളുടെ ഫാക്ടറി പ്രവർത്തനങ്ങൾക്ക് പൊതുവായ സോഫ്റ്റ്\u200cവെയർ മതിയെന്ന് തോന്നുന്നു.'), ('V', 'V', 'ബിനൂ, എല്ലാ പ്രക്രിയകളും ഒരുപോലെ ആണോ?'), ('A', 'A', 'വ്യത്യസ്ത സ്റ്റോക്ക്, ഓർഡർ 흐ാൿം ഉണ്ടെങ്കിൽ, കസ്റ്റം സോഫ്റ്റ്\u200cവെയർ ചിട്ടപ്പെടുത്തണം.'), ('V', 'wide', 'അവശ്യമായപ്പോൾ മാത്രം കസ്റ്റം പരിഹാരം.')],
 'സഹപ്രവർത്തകർക്കു ഇത്\u200c സഹായകരം\nവിതരണത്തിന് അയക്കൂ', topics.CTAS['soft'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് അല്ലെങ്കിൽ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ആലോചിക്കുകയാണോ? റെഡിമെയ്ഡ് അല്ലെങ്കിൽ കസ്റ്റം സോഫ്റ്റ്\u200cവെയർ തിരഞ്ഞെടുക്കുക. ആരാണ് ഇത്\u200c അയയ്ക്കേണ്ടത്?',
 cap_en='Planning a website or online shop? Choose between ready-made or custom software. Who should receive this?',
 cap_mg='Website allenkil online shop start cheyyan? Ready-made allenkil custom software select cheyyu. Ithu yaarinu send cheyyam?')
