# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt053', 'old_website', 'A', 'hotellobby', '3 കാര്യം: വെബ്സൈറ്റ് മെയിന്റ്നൻസ്', [('A', 'wide', 'ജെയ്സൺ, വെബ്സൈറ്റ് ഉണ്ടാക്കി കഴിഞ്ഞു പണി തീർന്നോ?'), ('V', 'V', 'നീതൂ, പിന്നെ എന്തൊക്കെയാണ് ബാക്കിയുള്ളത്?'), ('A', 'A', 'ബാക്ക്അപ്പ്, അപ്ഡേറ്റ്, സുരക്ഷ എന്നിവ നോക്കണം.'), ('V', 'wide', 'കാലാനുസൃതമായ മാറ്റങ്ങളും വളരെ പ്രധാനമാണ്.')],
 'വെബ്സൈറ്റ് സുഗമമായി നടക്കാൻ\nമെയിന്റ്നൻസ് വേണം', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് ഉണ്ടാക്കിയതിനു ശേഷവും ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='3 things to keep in mind for website maintenance after launch.',
 cap_mg='Website undakkiya tinum seshavum shraddhenda pradhanapetta moonu karyangal.')
