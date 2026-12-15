# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd052', 'education_agent', 'B', 'classroom', 'റെഡിമേഡ് സിആർഎം ആണോ\nകസ്റ്റം സിആർഎം ആണോ നല്ലത്?', [('A', 'wide', 'ആദർശേ, ഏജൻസിക്ക് റെഡിമേഡ് സിആർഎം മതിയോ അതോ പ്രത്യേകമായി ഉണ്ടാക്കണമോ?'), ('V', 'V', 'നിമ്മീ, നിങ്ങളുടെ ബിസിനസ്സിന്റെ ആവശ്യങ്ങൾ അനുസരിച്ച് തീരുമാനിക്കാം.'), ('A', 'A', 'തീരുമാനിക്കുമ്പോൾ എന്താണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ഫീച്ചറുകളും സ്ക്രീനുകളുടെ എണ്ണവുമാണ് ചെലവ് തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ഹോസ്റ്റിംഗ് മെയിന്റനൻസ് ആവശ്യങ്ങളും മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ആവശ്യങ്ങൾ പഠിച്ച് തീരുമാനിക്കാം.')],
 'ആവശ്യം അറിയൂ\nസിആർഎം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് ഏത് തരം സിആർഎം ആണ് അനുയോജ്യം എന്ന് മനസ്സിലാക്കൂ. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ. ഇതിൽ ഏതാണ് നിങ്ങള്\u200dക്ക് വേണ്ടത്?',
 cap_en='Choose between ready-made or custom CRM based on your business requirements. Which one do you prefer?',
 cap_mg='Ningalude business-inu ethu tharam CRM aanu anuyoajyam enn manassilaakkoo. Ethaanu ningalkku vendathu?')
