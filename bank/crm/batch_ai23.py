# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd102', 'real_estate', 'A', 'cafe', 'പ്രോപ്പർട്ടി ലീഡുകൾ പലയിടത്ത് ചിതറിയോ?', [('A', 'wide', 'റോഷാ, പ്രോപ്പർട്ടി എൻക്വയറികൾ പലയിടത്താണോ?'), ('V', 'V', 'ആൽവിനേ, എല്ലാ എൻക്വയറിയും ഒരു സിസ്റ്റത്തിൽ ആക്കാം.'), ('A', 'A', 'ആരൊക്കെ വിളിച്ചു എന്ന് അറിയാമോ?'), ('V', 'wide', 'ഓരോരുത്തരുടെയും നിലവിലെ അവസ്ഥ കാണാം.'), ('V', 'V', 'ഫോളോ അപ്പ് ഡേറ്റ് മിസ്സ് ആകില്ല.'), ('A', 'wide', 'ഇത് റിയൽ എസ്റ്റേറ്റിൽ വലിയ സഹായമാണ്.')],
 'കൃത്യമായ ഫോളോ അപ്പ്\nബിസിനസിന് വേഗത', topics.CTAS['crm'][0], theme='new',
 cap_ml='പ്രോപ്പർട്ടി എൻക്വയറികൾ കൈകാര്യം ചെയ്യാൻ എളുപ്പവഴി. കസ്റ്റമർ വിവരങ്ങൾ ഓർത്തു വെക്കാൻ സിസ്റ്റം വേണം. ഇത് ആർക്കാണ് ആവശ്യം?',
 cap_en='Manage property enquiries easily. Keep track of every customer. Who needs to see this?',
 cap_mg='Property enquiries handle cheyyanu ezu vazhi. Customer details save cheyyan system venam.')
