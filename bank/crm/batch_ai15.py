# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd072', 'education_agent', 'A', 'classroom', 'സ്റ്റുഡന്റ് എൻക്വയറികൾ പലയിടത്താണോ?', [('A', 'wide', 'ആദർശേ, സ്റ്റുഡന്റ് എൻക്വയറികൾ പലയിടത്താണോ?'), ('V', 'V', 'നിമ്മീ, എല്ലാ അപേക്ഷകളും ഒരു കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റത്തിൽ കൊണ്ടുവരണം.'), ('A', 'A', 'അത് സ്റ്റുഡന്റ്സിന് എങ്ങനെയാണ് ഉപകാരപ്പെടുന്നത്?'), ('V', 'wide', 'ഓരോ സ്റ്റുഡന്റിന്റെയും സ്റ്റാറ്റസ് പെട്ടെന്ന് കാണാം.'), ('V', 'V', 'ആർക്കൊക്കെ കോൾ ചെയ്യണം എന്ന് ആർക്കും എളുപ്പത്തിൽ അറിയാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഈ സിസ്റ്റം നോക്കാം.')],
 'എല്ലാ സ്റ്റുഡന്റ് വിവരങ്ങളും\nഒരു സിസ്റ്റത്തിൽ', topics.CTAS['crm'][0], theme='new',
 cap_ml='സ്റ്റുഡന്റ് എൻക്വയറികൾ കൃത്യമായി സൂക്ഷിക്കാൻ സിസ്റ്റം ഉപയോഗിക്കാം. ഓരോരുത്തരുടെയും നിലവിലെ അവസ്ഥ അറിയാൻ ഇത് സഹായിക്കും. ഈ രീതി നിങ്ങൾ പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Use a system to keep student enquiries accurately. This helps know the current status of each person. Have you tried this method?',
 cap_mg='Student enquiries krishtamayi sookshikkan system upayogikkam. Oruvarudeyum nilavile avastha ariyan ithu sahayıkkum. ee reethi ningal pareekshichittundo?')
