# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd133', 'delivery_business', 'B', 'office', 'ഡെലിവറി ബിസിനസിന് ആപ്പ് നിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, ഡെലിവറി ബിസിനസ് വിപുലമാക്കാൻ ഒരു മൊബൈൽ ആപ്പ് ചെയ്യണം എന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, ഉപഭോക്താക്കൾ ദിവസവും ഓർഡർ ചെയ്യുന്ന രീതിയാണോ നിങ്ങളുടെ ബിസിനസിൽ?'), ('A', 'A', 'അല്ല, ആഴ്ചയിൽ ഒരിക്കൽ ഒക്കെ ഓർഡർ ചെയ്യുന്നവരാണ് കൂടുതൽ.'), ('V', 'wide', 'എന്നാൽ ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാതെ ഉപയോഗിക്കാവുന്ന വെബ്സൈറ്റ് മതിയാകും.'), ('V', 'V', 'എപ്പോഴും ആവശ്യമില്ലാത്ത ആപ്പുകൾ ആളുകൾ ഫോണിൽ നിന്ന് അൺഇൻസ്റ്റാൾ ചെയ്യും.'), ('A', 'wide', 'അത് ശരിയാണല്ലോ, വെബ്സൈറ്റ് വഴിയുള്ള ഓർഡറിംഗ് രീതി ആദ്യം നോക്കാം.')],
 'ആവശ്യം അറിഞ്ഞ് മാത്രം\nആപ്പ് തിരഞ്ഞെടുക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഡെലിവറി ബിസിനസ്സ് ചെയ്യുന്നവർക്ക് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ? ഉപഭോക്താക്കളുടെ ഉപയോഗം അനുസരിച്ച് ഇത് എങ്ങനെ തീരുമാനിക്കാം എന്ന് മനസ്സിലാക്കൂ. ബിസിനസ് ഡിജിറ്റലാക്കാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Do you really need a mobile app for your delivery business or will a website suffice? Understand how customer usage pattern defines your tech choice.',
 cap_mg='Delivery businessin app venamo website mathiyo? Customer usage nokki engane theerumanikkam ennu nokkoo.')
