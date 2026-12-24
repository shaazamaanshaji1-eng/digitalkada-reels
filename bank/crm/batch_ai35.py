# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd153', 'education_agent', 'A', 'classroom', 'സ്റ്റുഡന്റ്സ് ഫോൺ നമ്പർ പലയിടത്താണോ?', [('A', 'wide', 'ആദർശേ, സ്റ്റുഡന്റ്സ് ഫോൺ നമ്പർ പലയിടത്താണോ?'), ('V', 'V', 'നിമ്മീ, അത് ഫോളോ അപ്പ് ചെയ്യാൻ വലിയ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'എങ്ങനെയാണ് ഇത് ശരിയാക്കേണ്ടത്?'), ('V', 'wide', 'എല്ലാ എൻക്വയറിയും ഒരിടത്ത് രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'V', 'ആർക്കൊക്കെ കോൾ ചെയ്തു എന്ന് നോക്കാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇത് മാറ്റാം.')],
 'വിവരങ്ങൾ ഒരിടത്ത്,\nഫോളോ അപ്പ് എളുപ്പത്തിൽ.', topics.CTAS['crm'][0], theme='faq',
 cap_ml='സ്റ്റുഡന്റ്സിന്റെ വിവരങ്ങൾ പലയിടത്താണോ? എല്ലാം ഒരിടത്ത് ക്രമീകരിക്കാൻ എന്ത് ചെയ്യണം?',
 cap_en='Are student contact details scattered? Bring everything into one place.',
 cap_mg='Students phone numbers palaidathano? ellaam oru sthalathu aakku.')
