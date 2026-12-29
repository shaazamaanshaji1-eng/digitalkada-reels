# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd177', 'sales_team', 'A', 'office', 'എക്സൽ ഷീറ്റിൽ ലിസ്റ്റ് വെച്ചാൽ\nഎന്താണ് കുഴപ്പം?', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീമിന് വേണ്ടി എൻക്വയറികൾ ഇപ്പോഴും എക്സൽ ഷീറ്റിലാണ് നോക്കുന്നത്.'), ('V', 'V', 'നേഹേ, അതിൽ വലിയൊരു പ്രശ്നമുണ്ട്. ഓരോരുത്തരും എപ്പോഴാണ് വിളിച്ചതെന്ന് കൃത്യമായി അറിയാൻ പറ്റില്ല.'), ('A', 'A', 'അതൊരു വലിയ തലവേദനയാണ്. വിളിച്ചവർക്ക് തന്നെ വീണ്ടും കോൾ പോകുന്നുണ്ട്.'), ('V', 'wide', 'ഒരു സിആർഎം ഉണ്ടെങ്കിൽ എല്ലാ എൻക്വയറികളും ഒരിടത്ത് വരും. ഓരോ കസ്റ്റമറുടെയും സ്റ്റാറ്റസ് കാണാം.'), ('V', 'V', 'പുതിയ ആളാണോ, വിളിച്ചതാണോ, അതോ ഡീൽ കഴിഞ്ഞതാണോ എന്ന് ആർക്കും പെട്ടെന്ന് മനസ്സിലാകും.'), ('A', 'wide', 'അപ്പോൾ ഡാറ്റ മിസ്സാകില്ലല്ലോ. ടീമിന് അത് എളുപ്പമാകും.')],
 'എക്സൽ മാറ്റാം\nസിആർഎം തുടങ്ങാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീം ഇപ്പോഴും എക്സൽ ഷീറ്റ് ആണോ ഉപയോഗിക്കുന്നത്? ഡാറ്റാ മാനേജ്മെന്റ് എളുപ്പമാക്കാൻ ഒരു സിആർഎം സിസ്റ്റം എങ്ങനെ സഹായിക്കുമെന്ന് നോക്കൂ. കേരളത്തിലെ ബിസിനസുകൾക്ക് ഇത് വളരെ ഉപകാരപ്പെടും. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Is your sales team still using Excel sheets? Learn how a CRM system can simplify your data management. Very useful for businesses in Kerala. Want to know more?',
 cap_mg='Ningalude sales team ippozhum Excel sheet aano upayogikkunnath? Data management eluppamaakkan oru CRM system engane sahayikkumennu nokkoo. Kerala-yile businesses-inu ithu valare upakarappedum. Kooduthal ariyan aagraharnundo?')

duo('crd180', 'real_estate', 'B', 'office', 'കസ്റ്റം സിആർഎം\nവേണോ റെഡിമേഡ് മതിയോ?', [('A', 'wide', 'രാഹുലേ, റിയൽ എസ്റ്റേറ്റ് സൈറ്റിലേക്ക് ഒരു സിആർഎം വേണം. റെഡിമേഡ് മതിയോ അതോ പ്രത്യേകം ചെയ്യിക്കണോ?'), ('V', 'V', 'നേഹേ, നമുക്ക് ആവശ്യമുള്ള കാര്യങ്ങൾ മാത്രം മതിയെങ്കിൽ കസ്റ്റം സിആർഎം ആണ് നല്ലത്.'), ('A', 'A', 'അതിൽ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'നമ്മുടെ ബിസിനസ് പ്രോസസ്സ് എങ്ങനെയാണെന്ന് നോക്കണം. അത് അനുസരിച്ചായിരിക്കും ഇതിന്റെ ഫീച്ചറുകൾ തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'സിമ്പിൾ ആയി ഉപയോഗിക്കാൻ പറ്റുന്ന രീതിയിൽ ഇത് ഡിസൈൻ ചെയ്യാം. അത് ടീമിന് എളുപ്പമാകും.'), ('A', 'wide', 'ശരിയാണ്. അനാവശ്യ ഫീച്ചറുകൾ ഒഴിവാക്കി നമുക്ക് വേണ്ടത് മാത്രം സെറ്റാക്കാം.')],
 'ആവശ്യം നോക്കി\nസിസ്റ്റം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായ സിആർഎം ഏതാണ്? കസ്റ്റം സിആർഎം ആണോ റെഡിമേഡ് ആണോ വേണ്ടതെന്ന് തീരുമാനിക്കാൻ സഹായിക്കുന്ന ചില കാര്യങ്ങൾ ഇതാ. കേരളത്തിലെ റിയൽ എസ്റ്റേറ്റ് ബിസിനസുകാർക്ക് ഇത് ഉപകാരപ്പെടും. കൂടുതൽ അറിയാൻ ചോദിക്കൂ.',
 cap_en='Which CRM is suitable for your business? Here are some factors to help you decide between custom and ready-made CRM. Useful for real estate businesses in Kerala. Ask to know more.',
 cap_mg='Ningalude business-inu anuyojyamaya CRM ethannu? Custom CRM aano ready-made aano vendathennu theerumanikkan sahayikkunna chila karyangal ithaa. Kerala-yile real estate business-ukaarkku ithu upakarappedum. Kooduthal ariyan chodikkoo.')

