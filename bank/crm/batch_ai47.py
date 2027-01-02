# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd216', 'real_estate', 'B', 'office', 'സിആർഎം എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ ഒരു സിആർഎം എടുക്കാൻ തീരുമാനിച്ചു, എന്തൊക്കെയാണ് ആദ്യം ചോദിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ ബിസിനസ് പ്രോസസ്സ് ആ സിസ്റ്റത്തിൽ എങ്ങനെ വർക്ക് ചെയ്യും എന്ന് ചോദിക്കണം.'), ('A', 'A', 'നമ്മുടെ ആവശ്യങ്ങൾ അവർക്ക് പറഞ്ഞു കൊടുക്കണോ?'), ('V', 'wide', 'അതെ, ഡാറ്റ സെക്യൂരിറ്റിയും ബാക്കപ്പും എങ്ങനെയാണെന്നും ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'പിന്നീട് ഫീച്ചറുകൾ കൂട്ടാൻ പറ്റുമോ എന്നും ഹോസ്റ്റിംഗ് എങ്ങനെയാണെന്നും അറിയണം.'), ('A', 'wide', 'ഇതൊക്കെ ചോദിച്ചിട്ട് തന്നെ തുടങ്ങാം, നന്ദി.')],
 'ശരിയായ ചോദ്യങ്ങൾ ചോദിച്ച്\nസിആർഎം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ഒരു സിആർഎം സിസ്റ്റം തിരഞ്ഞെടുക്കുന്നതിന് മുൻപ് ചോദിക്കേണ്ട പ്രധാന ചോദ്യങ്ങൾ. ബിസിനസ് ആവശ്യങ്ങൾക്കനുസരിച്ചുള്ള സിസ്റ്റം തന്നെ തിരഞ്ഞെടുക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കാണുക.',
 cap_en='Key questions to ask before choosing a CRM system. Ensure the system fits your business needs. See below for more details.',
 cap_mg='Oru CRM system thiranjedukkunnathinu munpu chodikkyenda pradhana chodyangal. Business aavashyangalkkanusarithulla system thanne thiranjedukkuka. Kooduthal vivarangalkku thazhe kaanuka.')

