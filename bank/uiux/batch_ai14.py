# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxt062', 'app_owner', 'B', 'classroom', '3 കാര്യം: മികച്ച യുഐ ഡിസൈൻ', [('A', 'wide', 'ആദർശേ, മികച്ച യുഐ ഡിസൈൻ ചെയ്യുമ്പോൾ 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നിമ്മീ, ഒന്ന്, സ്ക്രീൻ കാണാൻ വളരെ വ്യക്തവും മനോഹരവുമായിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, എല്ലാ ഫോണുകളിലും ഒരേ പോലെ ഡിസൈൻ വർക്ക് ചെയ്യണം.'), ('V', 'V', 'മൂന്ന്, പഴയ ഉപയോക്താക്കൾക്കും എളുപ്പത്തിൽ വായിക്കാൻ കഴിയണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ശ്രദ്ധിക്കാമല്ലോ.')],
 'മൂന്ന് കാര്യങ്ങൾ\nമികച്ച യുഐ', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='മികച്ച യുഐ ഡിസൈൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഇത് നിങ്ങളുടെ ആപ്പിന് സഹായിക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to keep in mind for a great UI design. This helps your app look better. Share this with your business friends.',
 cap_mg='Mikacha UI design cheyyumbol shraddhikkenda 3 kaaryangal enthokke yaanennu nokkaam. Ithu ningalude appinu sahaayikkum. Ee vivaram koottukarkku ayachu kodukkoo.')

