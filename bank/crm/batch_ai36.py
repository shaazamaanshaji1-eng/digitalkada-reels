# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crt159', 'sales_team', 'B', 'teashop', '3 കാര്യം: റെഡിമേഡ് സിആർഎം നോക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, റെഡിമേഡ് സിആർഎം എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ പറയാം.'), ('A', 'A', 'ആദ്യത്തെ കാര്യം എന്താണ് വിശദമാക്കുന്നത്?'), ('V', 'wide', 'നിങ്ങളുടെ ആവശ്യങ്ങൾ അതിൽ മുഴുവൻ ഉൾപ്പെടുന്നുണ്ടോ എന്ന് നോക്കുക.'), ('V', 'V', 'ഭാവിയിൽ ഡാറ്റ മാറ്റാൻ ഉള്ള എളുപ്പവും പരിശോധിക്കുക.'), ('A', 'wide', 'തീർച്ചയായും ഇത് ശ്രദ്ധിക്കാം.')],
 'റെഡിമേഡ് സിആർഎം\nശ്രദ്ധിക്കാൻ', topics.CTAS['crm'][0], theme='tip',
 cap_ml='റെഡിമേഡ് കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം തിരഞ്ഞെടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three important things to know when choosing a ready-made customer list system.',
 cap_mg='Ready-made customer list system theredukkumbol arinjirikkenda moonnu main karyangal.')
