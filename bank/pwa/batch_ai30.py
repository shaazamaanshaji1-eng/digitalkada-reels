# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd120', 'restaurant', 'B', 'teashop', 'നെറ്റ് പോയാലും\nവെബ്സൈറ്റ് വർക്ക് ചെയ്യുമോ?', [('A', 'wide', 'വിഷ്ണൂ, നമ്മുടെ റെസ്റ്റോറന്റ് മെനു കാണാൻ കസ്റ്റമർ വരുമ്പോൾ നെറ്റ് സ്ലോ ആയാൽ പ്രശ്നമല്ലേ?'), ('V', 'V', 'അനൂ, അതുകൊണ്ടാണ് പിഡബ്ല്യുഎ വേണമെന്ന് പറയുന്നത്, ഇത് ഓഫ്\u200cലൈനിലും വർക്ക് ചെയ്യും.'), ('A', 'A', 'വെബ്സൈറ്റ് എങ്ങനെയാ നെറ്റ് ഇല്ലാതെ കാണുന്നത്?'), ('V', 'wide', 'ഒരിക്കൽ ലോഡ് ആയാൽ പിന്നീട് ഇന്റർനെറ്റ് ഇല്ലെങ്കിലും മെനു പേജുകൾ കാണാൻ പറ്റും.'), ('V', 'V', 'ഫോണിലെ ക്യാഷ് മെമ്മറി ഉപയോഗിച്ചാണ് ഇത് സാധ്യമാകുന്നത്.'), ('A', 'wide', 'അപ്പോൾ കസ്റ്റമേഴ്സിന് വലിയ ആശ്വാസമാകുമല്ലോ, ഞാൻ ഇത് ഉടനെ ചെയ്യും.')],
 'ഓഫ്\u200cലൈനിലും\nബിസിനസ് നടക്കും', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലാതെ തന്നെ വെബ്സൈറ്റ് പ്രവർത്തിക്കുന്നത് കണ്ടിട്ടുണ്ടോ? പിഡബ്ല്യുഎ ഉപയോഗിച്ചാൽ നിങ്ങളുടെ റെസ്റ്റോറന്റ് മെനു ഓഫ്\u200cലൈനിലും കാണിക്കാം. കേരളത്തിലെ ഷോപ്പുകൾക്ക് ഇത് വളരെ ഗുണകരമാണ്.',
 cap_en='Can your website work offline? With PWA technology, customers can view your restaurant menu even without internet. Perfect for places with spotty connectivity.',
 cap_mg='Net illenkilum website kaanam. Restaurant menu offline-ayi kaanikkan PWA sahayikkum. Ithinne kurichu kooduthal ariyanam ennundo?')
