# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd205', 'nri_business', 'A', 'gulfoffice', 'എന്താണ് വെബ്സൈറ്റ് മെയിന്റനൻസ്?', [('A', 'wide', 'ആസിഫേ, എന്താണ് വെബ്സൈറ്റ് മെയിന്റനൻസ്?'), ('V', 'V', 'ഷഹാനേ, അപ്ഡേറ്റും സുരക്ഷയും നോക്കലാണ്.'), ('A', 'A', 'ഇത് എന്തിനാണ് ചെയ്യുന്നത്?'), ('V', 'wide', 'സൈറ്റ് തടസ്സമില്ലാതെ പ്രവർത്തിക്കാൻ.'), ('V', 'V', 'ചെറിയ മാറ്റങ്ങൾ വരുത്താനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'മെയിന്റനൻസ് ഉറപ്പാക്കൂ\nസൈറ്റ് സുരക്ഷിതമാക്കൂ', topics.CTAS['care'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് മെയിന്റനൻസ് എന്തിനാണെന്ന് അറിയാമോ? ഇത് ഗൾഫിലെ കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Why website maintenance matters. Send this to your brother in the Gulf.',
 cap_mg='Website maintenance ethukku. Send this to your brother in the Gulf.')
