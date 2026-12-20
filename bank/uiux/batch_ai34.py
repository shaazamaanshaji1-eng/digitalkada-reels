# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd163', 'startup_founder', 'B', 'teashop', 'മികച്ച ഡിസൈൻ തിരഞ്ഞെടുക്കാൻ 3 കാര്യം', [('A', 'wide', 'വിഷ്ണൂ, മികച്ച ഡിസൈൻ തിരഞ്ഞെടുക്കാൻ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'അനൂ, ഒന്നാമത്, ലളിതമായ ലേഔട്ട് ഉണ്ടായിരിക്കണം.'), ('V', 'V', 'രണ്ടാമത്, ചെറിയ ഫോണിലും കൃത്യമായി കാണണം.'), ('A', 'wide', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'V', 'പെട്ടെന്ന് കാര്യങ്ങൾ ചെയ്ത് തീർക്കാൻ പറ്റണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം അല്ലേ.')],
 'നല്ല ഡിസൈനിനായി\nഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കൂ', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ഒരു ബിസിനസ് ആപ്പിന് മികച്ച ഡിസൈൻ ലഭിക്കാൻ 3 പ്രധാന കാര്യങ്ങൾ നോക്കാം. ഉപയോക്താക്കൾക്ക് എളുപ്പമുള്ള രീതിയിൽ എങ്ങനെ ഡിസൈൻ ചെയ്യാം? നിങ്ങളുടെ അഭിപ്രായം പങ്കുവെക്കൂ.',
 cap_en='Here are 3 things to get the best design for your business app. How can you make it easier for your users? Share your thoughts below.',
 cap_mg='Migacha design theredukkan 3 kaaryangal nokkaam. Ellaarum chothikkaariulla ee karyangal shradhikkuka. Ningalude abhipraayam parayoo.')
