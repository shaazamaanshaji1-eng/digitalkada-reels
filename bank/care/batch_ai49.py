# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd226', 'old_website', 'B', 'teashop', 'എന്താണ് വെബ്സൈറ്റ് മെയിന്റനൻസ്\nപണം കളയുന്നത് വെറുതെയോ?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് മെയിന്റനൻസിന് എന്തിനാണ് പണം നൽകുന്നത്?'), ('V', 'V', 'അനൂ, സൈറ്റ് സുരക്ഷിതമായി സൂക്ഷിക്കാനും അപ്ഡേറ്റുകൾ ചെയ്യാനുമാണ്.'), ('A', 'A', 'അത് ചെയ്യാതിരുന്നാൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'ഹാക്ക് ചെയ്യപ്പെടാനുള്ള സാധ്യത വളരെ കൂടുതലാണ്.'), ('V', 'V', 'കൃത്യമായ ഫിക്സുകളും ബാക്ക്അപ്പും ഇതിൽ ഉൾപ്പെടുന്നു.'), ('A', 'wide', 'ഇനി കൃത്യമായി മെയിന്റനൻസ് ചെയ്യാൻ നോക്കാം.')],
 'സുരക്ഷയ്ക്കായി\nമെയിന്റനൻസ് അത്യാവശ്യമാണ്.', topics.CTAS['care'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് മെയിന്റനൻസ് എന്തിനാണ് എന്ന് പലർക്കും സംശയമുണ്ട്. അത് മാറ്റാം.',
 cap_en='Why website maintenance is crucial for your online presence.',
 cap_mg='Website maintenance enthinanu ennu palarkkum samshayamundu. Athu mattam.')
