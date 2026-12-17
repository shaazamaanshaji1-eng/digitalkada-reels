# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd183', 'handmade_seller', 'A', 'teashop', 'ഇത് നിങ്ങളുടെ കൂട്ടുകാരിക്ക് അയക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, ഹാൻഡ്മെയ്ഡ് സെയിലർക്ക് എന്ത് വേണം?'), ('V', 'V', 'അനൂ, സ്വന്തം ഡിജിറ്റൽ ഷോപ്പ്; ഫോട്ടോ ഗാലറി.'), ('A', 'A', 'ഇൻസ്റ്റഗ്രാം പോരാണോ?'), ('V', 'wide', 'ഇൻസ്റ്റഗ്രാം ട്രാഫിക് മാത്രം; ഷോപ്പ് സ്വന്തം വേണം.'), ('V', 'V', 'സ്വന്തം ഷോപ്പിൽ മേൽപ്പാട് സ്വന്തം.'), ('A', 'wide', 'ഞാൻ ഇത് കൂട്ടുകാരിക്ക് അയക്കും.')],
 'ഹാൻഡ്മെയ്ഡ് സെയിലർക്ക്\nഇത് അയക്കൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഹാൻഡ്മെയ്ഡ് സെയിലർമാരെ, സ്വന്തം ഡിജിറ്റൽ ഷോപ്പ് വേണം. ഇൻസ്റ്റഗ്രാം ട്രാഫിക് മാത്രം നൽകും; സ്വന്തം ഷോപ്പ് മേൽപ്പാട് ഉറപ്പ്. നിങ്ങളുടെ കൂട്ടുകാരിയെ ഹാൻഡ്മെയ്ഡ് ചെയ്യുന്നുണ്ടെങ്കിൽ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Handmade sellers, you need your own digital shop. Instagram only gives traffic; own shop secures email list. If your friend makes handmade items, send this to them.',
 cap_mg='Handmade sellers, ninge kitta own digital shop venum. Instagram only gives traffic; own shop secures email list. If your friend makes handmade items, send this to them.')

