# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd204', 'clinic', 'A', 'hotellobby', 'ക്ലിനിക്കിന് ആപ്പ് വേണോ\nപിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'ജെയ്സൺ, ക്ലിനിക്കിലെ ബുക്കിംഗിന് വേണ്ടി ഒരു മൊബൈൽ ആപ്പ് ചെയ്യണോ അതോ വെബ്സൈറ്റ് മതിയോ?'), ('V', 'V', 'നീതൂ, പലപ്പോഴും ഒരു പിഡബ്ല്യുഎ അല്ലെങ്കിൽ വെബ്സൈറ്റ് മതിയാകും, കസ്റ്റമർക്ക് ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല.'), ('A', 'A', 'ആപ്പ് ആകുമ്പോൾ ഫോണിൽ എപ്പോഴും കാണുമല്ലോ?'), ('V', 'wide', 'പക്ഷേ അപൂർവ്വമായി മാത്രം വരുന്നവർ ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യാൻ മടിക്കും, വെബ്സൈറ്റ് ലിങ്ക് വഴി ഉടനെ ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'വളരെ കൂടുതൽ ഫീച്ചറുകൾ ഉണ്ടെങ്കിൽ മാത്രമേ ആപ്പിനെ കുറിച്ച് ആലോചിക്കേണ്ടതുള്ളൂ.'), ('A', 'wide', 'ശരിയാണ്, കസ്റ്റമർക്ക് എളുപ്പം ഏതാണോ അത് ചെയ്യുന്നതാണ് ബുദ്ധി.')],
 'സൗകര്യം നോക്കി\nസാങ്കേതികവിദ്യ തിരഞ്ഞെടുക്കൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='ക്ലിനിക്കുകൾക്കും ചെറുകിട ബിസിനസുകൾക്കും ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ? ഉപഭോക്താക്കളുടെ സൗകര്യം നോക്കി തീരുമാനമെടുക്കാം.',
 cap_en='Do clinics need a mobile app or is a website enough? Choose the right technology based on customer convenience and features.',
 cap_mg='Clinic-ukalkkum cherukida business-ukalkkum app veno atho website mathiyo? Customers-inte soukaryam nokki theerumanamedukkam.')
