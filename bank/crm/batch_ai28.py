# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd128', 'sales_team', 'B', 'teashop', 'സെയിൽസ് ടീമിന്റെ ലീഡ്സ് എല്ലാം\nഒരു സ്ഥലത്ത്', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ സെയിൽസ് ടീമിലെ ഓരോരുത്തരും ഓരോ ലിസ്റ്റ് ആണ് സൂക്ഷിക്കുന്നത്.'), ('V', 'V', 'അനൂ, അതാണ് പ്രശ്നം, ഒരാൾ ജോലി നിർത്തിയാൽ ആ കസ്റ്റമർ വിവരങ്ങൾ ഒക്കെ പോകും.'), ('A', 'A', 'അത് ശരിയാണല്ലോ, ബിസിനസ് ഉടമയ്ക്ക് ഇതൊന്നും കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പറ്റും, ഒരു സിആർഎം ഉണ്ടെങ്കിൽ എല്ലാ ടീം മെമ്പേഴ്സിന്റെയും ലീഡ്സ് ഒരിടത്ത് വരും.'), ('V', 'V', 'ആര് എത്ര പേരെ വിളിച്ചു, എത്ര ബിസിനസ് വന്നു എന്ന് ഉടമയ്ക്ക് എപ്പോഴും നോക്കാം.'), ('A', 'wide', 'ഇത് കൊള്ളാം, ടീം മാറിയാലും ഡാറ്റ ബിസിനസ്സിൽ തന്നെ നിൽക്കുമല്ലോ.')],
 'ഡാറ്റ ബിസിനസ്സിന്റെ\nസ്വത്താണ്', topics.CTAS['crm'][0], theme='new',
 cap_ml='സെയിൽസ് ടീം മാറിക്കൊണ്ടിരുന്നാലും കസ്റ്റമർ വിവരങ്ങൾ നഷ്ടപ്പെടാതിരിക്കാൻ സിആർഎം അത്യാവശ്യമാണ്. എല്ലാ ലീഡുകളും ഒരു സെൻട്രൽ സിസ്റ്റത്തിൽ സൂക്ഷിക്കാം. കൂടുതൽ അറിയാൻ സിആർഎം എന്ന് ടൈപ്പ് ചെയ്യൂ.',
 cap_en="A CRM is essential to ensure customer data isn't lost when sales staff leave. Keep all leads in one central system for better control. Type CRM to know more.",
 cap_mg='Sales team maarikkondirunnalum customer details nashtappedadathirikkan CRM athyavashyam aanu. Ella leadsum oru central system-il sookshikkam. Kooduthal ariyan CRM ennu type cheyyu.')
