# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd130', 'boutique', 'A', 'shop', 'ബൗട്ടിക്കിസ്റ്റോക്ക് ഓൺലൈൻ കാണാം?', [('A', 'wide', 'സുരേഷേ, എന്റെ ബൗട്ടിക്കിൽ ഓൺലൈൻ ഷോപ്പ് ഉണ്ട്. അതെങ്കിൽ എന്ത് വേണം?'), ('V', 'V', 'ബിനൂ, അതെ, കസ്റ്റമർക്ക് കൺഫ്യൂഷൻ വരാൻ വേണ്ടി.'), ('A', 'A', 'ഡാലേറ്റഡ് അണസ് ഓൺലൈൻ കാണാൻ വേണ്ടി?'), ('V', 'wide', 'അതെ, അല്ലെങ്കിൽ കസ്റ്റമർ വിളിക്കും. നിങ്ങൾക്ക് ബുദ്ധിമുട്ട്.'), ('V', 'V', 'ഓർഡർ കിട്ടുമ്പോൾ സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'അതെങ്കിൽ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യാൻ സമയം വേണം.'), ('V', 'wide', 'അതെ, ഡെയിലി ചെക്ക് അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് മുതൽ ഓൺലൈൻ നോക്കും.')],
 'സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യൂ\nകസ്റ്റമർ സാറ്റിസ്ഫൈഡ്', topics.CTAS['shop'][0], theme='new',
 cap_ml='ബൗട്ടിക്കിസ്റ്റോക്ക് ഓൺലൈൻ കാണാം? ഡാലേറ്റഡ് അണസ് എങ്ങനെ അപ്ഡേറ്റ് ചെയ്യണം? ഓൺലൈൻ മാനേജ്മെന്റ് എങ്ങനെ ചെയ്യണം?',
 cap_en='Can boutique stock be seen online? How to update deleted items? How to manage online?',
 cap_mg='Boutique stock online kanam? Deleted items engane update cheyyanam? Online management engane?')

duo('spd131', 'spices_export', 'B', 'office', 'സ്പൈസ് എക്\u200cസ്പോർട്ടിൽ വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'രാഹുലേ, എനിക്ക് സ്പൈസ് എക്\u200cസ്പോർട്ട് ബിസിനസ് ഉണ്ട്. വെബ്സൈറ്റ് വേണോ എന്ന് ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹേ, അതെ, ഇൻറർനാഷണൽ കസ്റ്റമർക്ക് വിശ്വാസം വേണം.'), ('A', 'A', 'അതെങ്കിൽ എന്ത് എല്ലാം വെബ്സൈറ്റിൽ വേണം?'), ('V', 'wide', 'പ്രോഡക്റ്റ് ലിസ്റ്റ്, സി.എ.എഫ്. സർട്ടിഫിക്കറ്റ്, കോൺടാക്റ്റ് ഡിറ്റൈൽസ്.'), ('V', 'V', 'ഇൻക്വയറി ഫോം വെബ്സൈറ്റിൽ വേണം.'), ('A', 'A', 'അതെങ്കിൽ ഇൻക്വയറി വന്നാൽ ഇമെയിൽ വരും?'), ('V', 'wide', 'അതെ, നോട്ടിഫിക്കേഷൻ വെബ്സൈറ്റിൽ സ്വതന്ത്രമാക്കണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് മുതൽ ഇൻക്വയറി നോക്കും.')],
 'ഇൻക്വയറി നോക്കൂ\nബിസിനസ് വളരും', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്പൈസ് എക്\u200cസ്പോർട്ടിൽ വെബ്സൈറ്റ് വേണോ? ഇൻക്വയറി ഫോം എങ്ങനെ വെക്കണം? ഇൻറർനാഷണൽ കസ്റ്റമർ എങ്ങനെ വിശ്വസിക്കും?',
 cap_en='Is a website needed for spice export? How to place an inquiry form? How to trust international customers?',
 cap_mg='Spice export il website venamo? Inquiry form engane vekkam? International customer engane trust cheyyum?')

duo('spd133', 'nri_seller', 'A', 'gulfoffice', 'NRI യുടെ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യും?', [('A', 'wide', 'ആസിഫേ, എനിക്ക് NRI യുടെ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യാം. അതെങ്കിൽ എന്ത് വേണം?'), ('V', 'V', 'ഷഹാനേ, അതെ, ഓൺലൈൻ ഷോപ്പ് മാനേജ്മെന്റ് വേണം.'), ('A', 'A', 'അതെങ്കിൽ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യാൻ എന്ത് വേണം?'), ('V', 'wide', 'ഓർഡർ നോട്ടിഫിക്കേഷൻ, ഡെലിവറി അപ്ഡേറ്റ്, കസ്റ്റമർ സപ്പോർട്ട്.'), ('V', 'V', 'ഇൻസ്റ്റാഗ്രാം, വെബ്സൈറ്റ്, വാട്സ്ആപ്പ് എല്ലാം കണക്ട് ചെയ്യണം.'), ('A', 'A', 'അതെങ്കിൽ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യാൻ സമയം വേണം.'), ('V', 'wide', 'അതെ, ഡെയിലി ചെക്ക് അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് മുതൽ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യും.')],
 'ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യൂ\nNRI യുടെ ബിസിനസ് വളരും', topics.CTAS['shop'][0], theme='new',
 cap_ml='NRI യുടെ ഓൺലൈൻ ഷോപ്പ് മാനേജ് ചെയ്യും? ഓൺലൈൻ ഷോപ്പ് മാനേജ്മെന്റ് എങ്ങനെ ചെയ്യണം? NRI യുടെ ബിസിനസ് എങ്ങനെ വളരും?',
 cap_en="Manage NRI's online shop? How to manage online shop? How to grow NRI's business?",
 cap_mg='NRI ku online shop manage cheyyum? Online shop management engane cheyyanam? NRI ku business engane varum?')
