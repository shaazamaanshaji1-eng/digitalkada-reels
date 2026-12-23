# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd167', 'old_website', 'B', 'teashop', 'വെബ്സൈറ്റ് ചെലവ് എന്തുകൊണ്ട് മാറുന്നു?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ചെലവ് ഓരോരുത്തർക്കും മാറുന്നത് എന്തുകൊണ്ട്?'), ('V', 'V', 'അനൂ, പേജുകളുടെ എണ്ണം അനുസരിച്ച്.'), ('A', 'A', 'മറ്റെന്തൊക്കെയാണ് ഇതിനെ ബാധിക്കുന്നത്?'), ('V', 'wide', 'ഫീച്ചറുകളും ഹോസ്റ്റിംഗും.'), ('V', 'V', 'മാറ്റങ്ങൾ ആവശ്യപ്പെടുന്നത് അനുസരിച്ച്.'), ('A', 'wide', 'ഞാൻ കണക്കുകൂട്ടി നോക്കാം.')],
 'ചെലവ് വ്യത്യാസപ്പെടാം\nആവശ്യങ്ങൾ വ്യക്തമാക്കുക', topics.CTAS['care'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് ചെലവ് തീരുമാനിക്കുന്ന കാര്യങ്ങൾ.',
 cap_en='What decides the cost of a website.',
 cap_mg='Website selavu theerumanikkunna factors ethokke?')

