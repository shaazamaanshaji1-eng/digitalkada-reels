# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd220', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ ബാച്ചുകൾ ഓൺലൈനിൽ കാണിക്കാമോ?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിൽ ബാച്ച് ടൈമിംഗ് പറയാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നിമ്മീ, ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വഴി ഇത് എളുപ്പമാക്കാം.'), ('A', 'A', 'മാതാപിതാക്കൾക്ക് ഇത് കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'അവർക്ക് ഒഴിവുള്ള ബാച്ചുകൾ നേരിട്ട് നോക്കാം.'), ('V', 'V', 'സീറ്റ് വിവരങ്ങളും കൃത്യമായി മനസ്സിലാക്കാം.'), ('A', 'wide', 'ഇത് കാര്യങ്ങൾ വളരെ ലളിതമാക്കും.')],
 'ബാച്ചുകൾ കൃത്യമായി\nക്രമീകരിക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററിലെ ബാച്ചുകൾ എങ്ങനെ ഓൺലൈനിൽ മാനേജ് ചെയ്യാം എന്ന് നോക്കാം. മാതാപിതാക്കൾക്ക് ഇത് വളരെ എളുപ്പമായിരിക്കും. ഈ വിവരം ഒരു ട്യൂഷൻ നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to manage tuition batches online. This makes it easy for parents. Send this to someone who runs a tuition centre.',
 cap_mg='Tuition batchugal engane onlineil managr cheyyam? Share this with your tuition teacher friend.')
