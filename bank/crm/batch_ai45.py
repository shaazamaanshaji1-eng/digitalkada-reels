# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd203', 'service_business', 'B', 'cafe', 'സിആർഎം ചെയ്യാൻ എന്തൊക്കെ\nകാര്യങ്ങൾ ചോദിക്കണം?', [('A', 'wide', 'റോഷാ, എന്റെ സർവീസ് സെന്ററിലേക്ക് ഒരു സിആർഎം വേണം. എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ സെയിൽസ് ടീം ഇപ്പോൾ എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത് എന്ന് നോക്കണം.'), ('A', 'A', 'അതറിയാൻ എന്താണ് ചെയ്യുക?'), ('V', 'wide', 'എത്ര സ്റ്റാഫ് ഉപയോഗിക്കും, എന്തൊക്കെ ഫീച്ചറുകൾ വേണം എന്നതിനനുസരിച്ചാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'റെഡിമേഡ് സിസ്റ്റം വേണോ അതോ കസ്റ്റം ആയി ഉണ്ടാക്കണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ശരിയാണ്, ഓരോ ബിസിനസ്സിനും ആവശ്യങ്ങൾ വ്യത്യസ്തമാണല്ലോ.')],
 'ശരിയായ സിആർഎം\nതിരഞ്ഞെടുക്കാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ഒരു സിആർഎം സിസ്റ്റം പ്ലാൻ ചെയ്യുമ്പോൾ നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ കൃത്യമായി മനസ്സിലാക്കണം. ഫീച്ചറുകളും സ്റ്റാഫ് എണ്ണവുമാണ് ഇതിൽ പ്രധാനം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Choosing the right CRM depends on your specific business workflow and team size. Don't know where to start? We can help you plan.",
 cap_mg='CRM cheyyan enthokke karyangal chodikkanam? Business workflow anusarichu venam CRM thiranjedukkan. Kooduthal ariyan comment cheyu.')
