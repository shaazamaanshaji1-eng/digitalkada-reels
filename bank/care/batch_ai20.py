# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd092', 'nri_business', 'B', 'home', 'വെബ്സൈറ്റും ഹോസ്റ്റിംഗും ഒന്നാണോ?', [('A', 'wide', 'അരുണേ, വെബ്സൈറ്റും ഹോസ്റ്റിംഗും ഒന്നാണോ?'), ('V', 'V', 'സ്നേഹേ, രണ്ടും രണ്ടു കാര്യങ്ങളാണ്.'), ('A', 'A', 'വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ഡൊമെയ്ൻ പേരാണ്, ഹോസ്റ്റിംഗ് സ്ഥലമാണ്.'), ('V', 'V', 'സൈറ്റ് പ്രവർത്തിക്കാൻ രണ്ടും വേണം.'), ('A', 'wide', 'ഇത് മനസ്സിലായത് നന്നായി.')],
 'ഡൊമെയ്നും ഹോസ്റ്റിംഗും\nരണ്ടും പ്രധാനപ്പെട്ടവ', topics.CTAS['care'][0], theme='new',
 cap_ml='വെബ്സൈറ്റും ഹോസ്റ്റിംഗും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ?',
 cap_en='Do you know the difference between a domain and web hosting? Learn the basics.',
 cap_mg='Website-um hosting-um thammilulla vyathyasam enthaanennu ariyaamo?')
