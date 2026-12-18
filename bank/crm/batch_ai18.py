# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd081', 'real_estate', 'A', 'hotellobby', 'പ്രോപ്പർട്ടി എൻക്വയറികൾ പലയിടത്താണോ?', [('A', 'wide', 'ജെയ്സൺ, പ്രോപ്പർട്ടി എൻക്വയറികൾ പലയിടത്താണോ?'), ('V', 'V', 'നീതൂ, ആപ്പ് വഴി വരുന്ന കോൾ നോക്കണം.'), ('A', 'A', 'എല്ലാം ഒരുമിച്ച് വെക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം ഉപയോഗിക്കാം.'), ('V', 'V', 'സ്റ്റാഫ് മാറினாலும் വിവരങ്ങൾ നഷ്ടപ്പെടില്ല.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ ശരിയാക്കാം.')],
 'വിവരങ്ങൾ നഷ്ടപ്പെടാതെ\nസൂക്ഷിക്കാം എപ്പോഴും', topics.CTAS['crm'][0], theme='faq',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് എൻക്വയറികൾ പലയിടത്ത് ആകുന്നത് ഒഴിവാക്കുക. എല്ലാ കസ്റ്റമർ വിവരങ്ങളും ഒരു സിസ്റ്റത്തിൽ സൂക്ഷിക്കുക. ഈ വിവരം മറ്റുള്ളവർക്ക് ഉപകാരപ്പെടുമോ?',
 cap_en='Manage real estate enquiries in one place. Keep all customer details secure. Did you find this tip useful?',
 cap_mg='Real estate enquiries palayidathaanel sheriyaakkuka. Customer details oru sthalathu vekkuka. Ithu upayogapradamo?')
