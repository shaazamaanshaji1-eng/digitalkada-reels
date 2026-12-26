# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd245', 'startup_founder', 'B', 'teashop', 'എന്താണ് ഡിസൈൻ ടൈംലൈൻ മാറ്റുന്നത്?', [('A', 'wide', 'വിഷ്ണൂ, എന്തുകൊണ്ടാണ് ഡിസൈൻ ടൈംലൈൻ മാറിപ്പോകുന്നത്?'), ('V', 'V', 'അനൂ, പദ്ധതിയുടെ ഫീച്ചറുകളും പേജുകളുടെ എണ്ണവും അനുസരിച്ച് ഇത് മാറും.'), ('A', 'A', 'ഇത് എങ്ങനെ മുൻകൂട്ടി അറിയാം?'), ('V', 'wide', 'ആദ്യം തന്നെ കൃത്യമായ ആവശ്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'V', 'ഓരോ പ്രോജക്റ്റും വ്യത്യസ്തമായതിനാൽ സമയം മാറും.'), ('A', 'wide', 'ഞാൻ ഇത് ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ\nവ്യക്തത നേടൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഡിസൈൻ ടൈംലൈൻ മാറാൻ കാരണം എന്താണ്? ഇത് തീരുമാനിക്കുന്നത് എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='Why does the design timeline change? Know what decides this for projects.',
 cap_mg='Design timeline maarana kaaranam enthaanu? Ithu തീരുമാനikkunnathu enthennaannu ariyuka.')
