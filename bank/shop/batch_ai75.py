# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd328', 'handmade_seller', 'A', 'home', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nഎങ്ങനെ തുടങ്ങാം?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ ഷോപ്പിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റ് ചെയ്യാൻ എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'V', 'സ്നേഹേ, ഓരോ ഇടപാടിനും ചെറിയൊരു ഫീസ് നൽകേണ്ടി വരും. ഇതിനായി കെവൈസി പൂർത്തിയാക്കണം.'), ('A', 'A', 'കെവൈസി ചെയ്യാൻ ബിസിനസ് രേഖകൾ വേണോ?'), ('V', 'wide', 'അതെ, ബാങ്ക് വിവരങ്ങളും തിരിച്ചറിയൽ രേഖകളും നൽകിയാലേ പണം അക്കൗണ്ടിലേക്ക് വരൂ.'), ('V', 'V', 'ഇത് സെറ്റ് ചെയ്താൽ ഉപഭോക്താക്കൾക്ക് യുപിഐ വഴി എളുപ്പത്തിൽ പണമടയ്ക്കാം.'), ('A', 'wide', 'ശരി, എങ്കിൽ രേഖകൾ എല്ലാം വേഗം റെഡിയാക്കാം.')],
 'സുരക്ഷിതമായി പണം\nബാങ്കിലെത്താൻ ഇത് വേണം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എങ്ങനെ സെറ്റ് ചെയ്യാം എന്ന് നോക്കാം. കെവൈസി നടപടികൾ കൃത്യമായി ചെയ്യേണ്ടത് അത്യാവശ്യമാണ്.',
 cap_en='Learn how to set up a payment gateway for your online shop. Completing KYC procedures is essential for smooth transactions.',
 cap_mg='Online shoppil payment gateway engane set cheyyam ennu nokkam. KYC nadapadikal krithyamayi cheyyendath athyavashyamannu.')
