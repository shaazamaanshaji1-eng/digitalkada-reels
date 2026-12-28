# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd247', 'shop_owner', 'A', 'shop', 'എഐ കണ്ടന്റ് സിസ്റ്റത്തിൽ\nഇത് ശ്രദ്ധിക്കണം', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിലെ പോസ്റ്റുകൾ എഴുതാൻ എഐ ഉപയോഗിക്കുമ്പോൾ എന്തെങ്കിലും പ്രത്യേകമായി നോക്കണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, എഐ ടൂളുകൾക്ക് വ്യക്തമായ റൂളുകൾ പറഞ്ഞു കൊടുത്തില്ലെങ്കിൽ വലിയ അബദ്ധം പറ്റും.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? നമ്മൾ പറയുന്ന കാര്യങ്ങൾ തന്നെയല്ലേ അത് എഴുതുന്നത്?'), ('V', 'wide', 'അല്ല, എന്ത് പറയണം എന്നും എന്ത് ഒഴിവാക്കണം എന്നും കൃത്യമായി പ്ലാൻ ചെയ്ത് സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'റൂളുകൾ ഇല്ലാതെ വിട്ടാൽ ഒരേ കാര്യങ്ങൾ തന്നെ വീണ്ടും വീണ്ടും എഴുതാൻ സാധ്യത കൂടുതലാണ്.'), ('A', 'wide', 'അപ്പോൾ എഐ എഴുതിയാലും നമ്മൾ അതൊന്ന് ചെക്ക് ചെയ്യേണ്ടി വരും അല്ലേ?')],
 'റൂളുകൾ സെറ്റ് ചെയ്താൽ\nകണ്ടന്റ് കൃത്യമാകും', topics.CTAS['aic'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിന്റെ സോഷ്യൽ മീഡിയ കണ്ടന്റ് എഐ ഉപയോഗിച്ച് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? റൂളുകൾ സെറ്റ് ചെയ്യുന്നതിനെ പറ്റി കൂടുതൽ അറിയാം. നിങ്ങളുടെ ബിസിനസ് പേജിൽ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en="Planning to use AI for your shop's social media content? Learn why setting clear rules is essential for quality content. Have you tried this for your business page?",
 cap_mg='Ningalude shopinte social media content AI upayogichu plan cheyyunnundo? Rules set cheyyunnathine patti kooduthal ariyam. Ningalude business pagil ithu pareekshichittundo?')

duo('act253', 'busy_owner', 'B', 'office', '3 കാര്യം: എഐ കണ്ടന്റ്\nസിസ്റ്റം പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സിന് വേണ്ടി ഒരു എഐ കണ്ടന്റ് സിസ്റ്റം ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ഒന്നാമതായി, എഐക്ക് നൽകേണ്ട റൂളുകൾ കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത്, കണ്ടന്റ് ഷെഡ്യൂൾ ചെയ്യാനുള്ള ടൂളുകൾ കൃത്യമായി ലിങ്ക് ചെയ്യണം.'), ('V', 'V', 'മൂന്നാമതായി, സിസ്റ്റം ഉണ്ടാക്കുന്ന കണ്ടന്റ് ഇടയ്ക്കിടെ പരിശോധിക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ സിസ്റ്റം സ്മൂത്തായി നടക്കും അല്ലേ?')],
 'ശരിയായ പ്ലാനിംഗ്\nവിജയത്തിന് അത്യാവശ്യം', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ സിസ്റ്റം പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ ബിസിനസ്സിൽ കണ്ടന്റ് ഓട്ടോമേഷൻ പരീക്ഷിക്കാൻ താല്പര്യമുണ്ടോ?',
 cap_en='3 important things to consider when planning an AI content automation system. Are you interested in trying content automation in your business?',
 cap_mg='AI content automation system plan cheyyumpol sradhikkenda 3 pradhana karyangal. Ningalude businessil content automation pareekshikkan thalparyamundo?')

