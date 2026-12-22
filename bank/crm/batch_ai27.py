# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd120', 'sales_team', 'A', 'canteen', 'എക്സൽ ഷീറ്റിൽ ലീഡ്സ്\nസൂക്ഷിക്കുന്നത് കൊണ്ടാണോ\nഈ പ്രശ്നം?', [('A', 'wide', 'അമലേ, ഞാൻ എല്ലാ വിവരങ്ങളും എക്സലിൽ കൃത്യമായി എഴുതി വെക്കാറുണ്ട്.'), ('V', 'V', 'ആതിരേ, എക്സലിൽ ഡാറ്റ വെറുതെ ഇരിക്കും, പക്ഷെ ടീമിന് അത് കൃത്യമായി ഫോളോ അപ്പ് ചെയ്യാൻ കഴിയില്ല.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'സ്റ്റാഫ് മാറുമ്പോൾ പഴയ വിവരങ്ങൾ പലപ്പോഴും നഷ്ടപ്പെടാൻ സാധ്യത കൂടുതലാണ്.'), ('V', 'V', 'ഒരു സിആർഎം ഉണ്ടെങ്കിൽ എല്ലാ നോട്ട്സുകളും ഹിസ്റ്ററിയും അവിടെ തന്നെ ഉണ്ടാകും.'), ('A', 'wide', 'എക്സലിൽ നിന്ന് സിആർഎമ്മിലേക്ക് മാറേണ്ട സമയം കഴിഞ്ഞു അല്ലേ?')],
 'എക്സൽ ഷീറ്റിൽ നിന്നും\nസിആർഎമ്മിലേക്ക് മാറാം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ലീഡുകൾ ഇപ്പോഴും എക്സൽ ഷീറ്റിലാണോ? എന്തുകൊണ്ട് ഒരു സിആർഎം അത്യാവശ്യമാണെന്ന് ഈ വീഡിയോയിലൂടെ മനസ്സിലാക്കാം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Are you still storing leads in Excel? Learn why a CRM is better for your business growth. Comment your doubts below.',
 cap_mg='Excel sheet-il leads sookshikkunnathu kondulla prashnangal enthellam? CRM-lekku marunnathinte gunangale patti ariyan comment cheyyu.')

duo('crd122', 'education_agent', 'A', 'classroom', 'സിആർഎം ചെയ്യാൻ\nഎത്ര പണം വേണമെന്ന്\nഎങ്ങനെ അറിയാം?', [('A', 'wide', 'ആദർശേ, എന്റെ ഏജൻസിക്ക് ഒരു സിആർഎം വേണം, പക്ഷെ ഇതിന്റെ ചിലവ് എങ്ങനെയാണ് വരുന്നത്?'), ('V', 'V', 'നിമ്മീ, അത് നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾക്കും ടീമിന്റെ എണ്ണത്തിനും അനുസരിച്ച് മാറും.'), ('A', 'A', 'അപ്പോൾ ഫിക്സഡ് ആയിട്ട് ഒരു തുക പറയാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ഇല്ല, എത്ര പേർക്ക് ലോഗിൻ വേണം, എന്തൊക്കെ ഫീച്ചറുകൾ വേണം എന്നതിലാണ് കാര്യം.'), ('V', 'V', 'റെഡിമേഡ് എടുക്കണോ അതോ കസ്റ്റം ആയി ഉണ്ടാക്കണോ എന്ന് ആദ്യം തീരുമാനിക്കണം.'), ('A', 'wide', 'മനസ്സിലായി, ആവശ്യങ്ങൾ കൃത്യമായി പറഞ്ഞാൽ മാത്രമേ വ്യക്തത കിട്ടൂ.')],
 'ആവശ്യങ്ങൾ അറിഞ്ഞ്\nസിസ്റ്റം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ഒരു സിആർഎം സെറ്റ് ചെയ്യുമ്പോൾ അതിന്റെ ചിലവ് തീരുമാനിക്കുന്ന ഘടകങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് ഇത് മാറും. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='What factors determine the cost of a CRM for your business? It depends on your specific requirements and team size. Comment for info.',
 cap_mg='CRM cheyyan ethra panam aakum? Ningalude business avashyangal anusarichu maatraame ithu parayan sadhikkyu. Kooduthal ariyan comment cheyyu.')

duo('crd123', 'trader', 'B', 'shop', 'പഴയ കസ്റ്റമറെ\nതിരിച്ചറിയാൻ വൈകുന്നുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, പഴയൊരു കസ്റ്റമർ വിളിക്കുമ്പോൾ അവർ മുൻപ് എന്ത് വാങ്ങിയെന്ന് ഓർക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ബിനൂ, സിആർഎമ്മിൽ ഫോൺ നമ്പർ അടിച്ചാൽ അവരുടെ മുഴുവൻ ഹിസ്റ്ററിയും കാണാം.'), ('A', 'A', 'അത് കൊള്ളാമല്ലോ, അവർക്ക് എന്ത് താല്പര്യമാണെന്ന് മുൻകൂട്ടി അറിയാമല്ലോ.'), ('V', 'wide', 'അതെ, അത് കസ്റ്റമർക്ക് നിങ്ങളോടുള്ള വിശ്വാസം വർദ്ധിപ്പിക്കാൻ സഹായിക്കും.'), ('V', 'V', 'മുൻപ് അവർ ചോദിച്ച കാര്യങ്ങൾ വെച്ച് സംസാരിക്കുമ്പോൾ സെയിൽസ് എളുപ്പമാകും.'), ('A', 'wide', 'ഇനി കസ്റ്റമറെ വിളിപ്പുറത്ത് അറിയാൻ ഈ സിസ്റ്റം വേണം.')],
 'കസ്റ്റമർ ഹാപ്പി\nബിസിനസ് സൂപ്പർ', topics.CTAS['crm'][0], theme='new',
 cap_ml='ട്രേഡിങ്ങ് ബിസിനസിൽ പഴയ കസ്റ്റമർമാരുടെ വിവരങ്ങൾ എങ്ങനെ പെട്ടെന്ന് കണ്ടെത്താം? ഒരു സിആർഎം നിങ്ങളുടെ കസ്റ്റമർ റിലേഷൻ മെച്ചപ്പെടുത്തും. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Quickly access customer history in your trading business with a CRM. Improve customer relations and boost sales. Comment for more details.',
 cap_mg='Pazhaya customer-e thirichariyan CRM engane sahayikkum? Customer history viral thubbil ariyan CRM ennu comment cheyyu.')

duo('crt125', 'sales_team', 'A', 'office', '3 കാര്യം:\nസിആർഎം സെറ്റ്\nചെയ്യുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ സെയിൽസ് ടീമിന് ഒരു സിആർഎം വേണം, എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ഒന്നാമതായി, ടീമിന് ഉപയോഗിക്കാൻ എളുപ്പമുള്ള സിസ്റ്റം ആയിരിക്കണം.'), ('V', 'V', 'രണ്ടാമത്, മൊബൈലിലും ലാപ്ടോപ്പിലും ഒരുപോലെ വർക്ക് ചെയ്യണം.'), ('A', 'wide', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'V', 'റിപ്പോർട്ടുകൾ കൃത്യമായി കിട്ടുന്ന ഒന്നായിരിക്കണം, എങ്കിലേ നമുക്ക് വിലയിരുത്താൻ പറ്റൂ.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ നോക്കി തന്നെ ഞങ്ങൾ ഒരു സിസ്റ്റം കണ്ടെത്താം.')],
 'ശരിയായ സിസ്റ്റം\nബിസിനസ് വളർത്തും', topics.CTAS['crm'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീമിനായി ഒരു സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. കൂടുതൽ അറിയാൻ സിആർഎം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to consider when choosing a CRM for your sales team. Ensure ease of use and mobile accessibility. Comment CRM for more info.',
 cap_mg='Sales team-inu vendi CRM thiranjedukkumbol ee 3 karyangal sradhikkuka. Business valarthan CRM sahayikkum. CRM ennu comment cheyyu.')

