# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd178', 'nri_business', 'B', 'gulfoffice', '3 കാര്യം: വെബ്സൈറ്റ് ചെലവ്\nതീരുമാനിക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'ആസിഫേ, വെബ്സൈറ്റിന്റെ ചെലവ് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'V', 'ഷഹാനേ, പേജുകളുടെ എണ്ണവും ഫീച്ചറുകളും അനുസരിച്ച് അത് മാറും.'), ('A', 'A', 'മറ്റ് എന്തൊക്കെ കാര്യങ്ങളാണ് ഉള്ളത്?'), ('V', 'wide', 'ഹോസ്റ്റിംഗ് തിരഞ്ഞെടുക്കുന്ന രീതിയും മെയിന്റനൻസും അതിൽ പെടും.'), ('V', 'V', 'ആവശ്യകതകൾ വ്യക്തമാക്കിയാൽ കൃത്യമായ പ്ലാൻ ഉണ്ടാക്കാം.'), ('A', 'wide', 'ഞാൻ ആദ്യം ആവശ്യങ്ങൾ ലിസ്റ്റ് ചെയ്തു നോക്കാം.')],
 'ആവശ്യങ്ങൾ അനുസരിച്ച്\nചെലവ് മാറും', topics.CTAS['care'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മാണ ചെലവ് ഏതൊക്കെ ഘടകങ്ങളെ ആശ്രയിച്ചാണിരിക്കുന്നത്? പ്രവാസികളായ ബിസിനസുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 factors that determine your website cost. Send this to a brother in the Gulf.',
 cap_mg='Website cost theerumaanikkunna 3 karyangal. Send this to a brother in the Gulf.')
