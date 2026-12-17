# pwa: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd064', 'institute', 'B', 'classroom', 'എന്റെ ബിസിനസിന് ആപ്പ് വേണോ PWA മതിയോ?', [('A', 'wide', 'ആദർശേ, ഞാൻ ഒരു ഇൻസ്റ്റിറ്റ്യൂട്ട് നടത്തുന്നു. ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ?'), ('V', 'V', 'നിമ്മീ, ആൻഡ്രോയിഡ് ഉപയോക്താക്കൾക്കും ഐഫോൺ ഉപയോക്താക്കൾക്കും ഒരേ പ്ലാറ്റ്ഫോമിൽ പ്രവർത്തിക്കണം എങ്കിൽ പിഡബ്ല്യുഎ മതി.'), ('A', 'A', 'ആപ്പ് ഡവലപ്മെന്റ് സമയം കുറവല്ലേ?'), ('V', 'wide', 'അതെ. ഒറ്റ കോഡ് മതി. ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരേപോലെ പ്രവർത്തിക്കും.'), ('V', 'V', 'പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ ഉപയോഗിക്കാം. അപ്ഡേറ്റുകൾ ഉടൻ ലഭിക്കും.'), ('A', 'wide', 'എന്റെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ഇത് മതി. ഇന്ന് തന്നെ ചോദിക്കാം.')],
 'ഒരു കോഡ് മതി\nഎല്ലാ ഡിവൈസിലും', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ? ഒറ്റ കോഡ് മതി എല്ലാ ഡിവൈസിലും പ്രവർത്തിക്കാൻ. നിങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിനും ഇത് വേണോ?',
 cap_en='App or PWA? One code works on all devices. Does your institute need this?',
 cap_mg='App veyano atho PWA mathiyano? Otha code mathi ellathu device-um pravarthikkay. Ninge institute-kuum ith veyano?')

