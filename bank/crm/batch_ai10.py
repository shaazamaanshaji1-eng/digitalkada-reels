# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd049', 'education_agent', 'B', 'classroom', 'എക്സൽ ഷീറ്റിൽ ലീഡ്സ് വെച്ചാൽ കുഴപ്പം', [('A', 'wide', 'ആദർശേ, ഡാറ്റാ സേവ് ചെയ്യാൻ എക്സൽ ആണോ ഉപയോഗിക്കുന്നത്?'), ('V', 'V', 'നിമ്മീ, അതെ, എല്ലാവരും അത് തന്നെയല്ലേ ചെയ്യുന്നത്.'), ('A', 'A', 'ആരാണ് വിളിക്കേണ്ടത് എന്ന് അറിയാൻ ബുദ്ധിമുട്ടാകും.'), ('V', 'wide', 'സ്റ്റാറ്റസ് മാറ്റങ്ങൾ അറിയാൻ പ്രത്യേക സിസ്റ്റം വേണം.')],
 'എക്സൽ മാറ്റാം\nസിസ്റ്റം ഉപയോഗിക്കാം', topics.CTAS['crm'][0], theme='new',
 cap_ml='എക്സൽ ഷീറ്റിൽ കസ്റ്റമർ ഡാറ്റ വെക്കുമ്പോൾ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എന്തൊക്കെയാണ്? പുതിയ രീതി അറിയാം.',
 cap_en='What are the issues when keeping customer data in Excel sheets? Learn the new way.',
 cap_mg='Excel sheet-il customer data vekkumbol undakunna prasgനngal enthokkeyanu? Puthiya reethi ariyam.')
