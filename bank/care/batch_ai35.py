# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt156', 'new_business', 'B', 'classroom', '3 കാര്യം: വെബ്സൈറ്റ് ചെലവ് അറിയാൻ', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റ് ചെലവ് എങ്ങനെ തീരുമാനിക്കാം?'), ('V', 'V', 'നിമ്മീ, പേജുകളുടെ എണ്ണം നോക്കണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ഫീച്ചറുകളും ഡിസൈനും പ്രധാനമാണ്.'), ('V', 'V', 'ആവശ്യങ്ങൾ വ്യക്തമാക്കിയാൽ തുക അറിയാം.'), ('A', 'wide', 'ഞാൻ ലിസ്റ്റ് തയ്യാറാക്കാം.')],
 'ആവശ്യങ്ങൾ പറഞ്ഞാൽ\nചെലവ് മനസ്സിലാക്കാം', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് ചെലവ് തീരുമാനിക്കുന്ന പ്രധാന ഘടകങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='3 things that decide your website cost and how to plan it.',
 cap_mg='3 karyangal: Website cost decision factors.')
