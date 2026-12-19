# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd118', 'old_website', 'B', 'teashop', 'വെബ്സൈറ്റ് മെയിന്റനൻസ് കൃത്യമായി വേണം', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് മെയിന്റനൻസ് കൃത്യമായി വേണം'), ('V', 'V', 'അനൂ, സൈറ്റ് സുരക്ഷിതമായിരിക്കാൻ ഇത് വേണം.'), ('A', 'A', 'ഇത് എന്തിനാണ് ചെയ്യുന്നത്?'), ('V', 'wide', 'അപ്ഡേറ്റുകളും ചെറിയ മാറ്റങ്ങളും വരുത്താൻ.'), ('V', 'V', 'തകരാറുകൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് ചെയ്യാൻ പറയാം.')],
 'മെയിന്റനൻസ് സൈറ്റിന്റെ\nആയുസ്സ് കൂട്ടും.', topics.CTAS['care'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് മെയിന്റനൻസ് കൃത്യമായി ചെയ്യുന്നത് സൈറ്റിന്റെ സുരക്ഷയ്ക്ക് നല്ലതാണ്.',
 cap_en='Regular website maintenance keeps the site secure and updated.',
 cap_mg='Website maintenance krithyമായി cheyyunnathu site-inte surakshakku nallathanu.')
