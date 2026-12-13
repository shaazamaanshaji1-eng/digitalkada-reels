# crm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd044', 'education_agent', 'B', 'classroom', 'സെമിനാർ വന്നവർ ഫോൺ ചെയ്തില്ലേ?', [('A', 'wide', 'ആദർശേ, സെമിനാറിൽ രജിസ്റ്റർ ചെയ്തവരിൽ പകുതിയോട് വിളിച്ചില്ല.'), ('V', 'V', 'നിമ്മീ, എങ്ങനെ ഓർത്തു?'), ('A', 'A', 'CRM-ൽ ന്യൂ എൻക്വയറി സ്റ്റാറ്റസ് ക്ലിക്കാൻ മാത്രം.'), ('V', 'wide', 'ഓരോ സ്റ്റുഡന്റിലേക്കും ടൈം അനുസരിച്ച് റിമൈണ്ടർ.')],
 'ഓരോ വിദ്യാർത്ഥിക്കും\nഓർമ്മപ്പെടുത്തൽ', topics.CTAS['crm'][0], theme='new',
 cap_ml='എഡൂക്കേഷൻ ഏജന്റ്സിന് സെമിനാർ പങ്കെടുക്കുന്നവരെ മറക്കരുത്. CRM ഉപയോഗിച്ച് ഓരോ സ്റ്റുഡന്റിലേക്കും ഫോളോ അപ്പ് റിമൈണ്ടറുകൾ കിട്ടും. നിങ്ങളുടെ ഏജൻസി ഇപ്പോൾ ഏത് രീതിയിലാണ് സ്റ്റുഡന്റുകളെ ട്രാക്ക് ചെയ്യുന്നത്?',
 cap_en="Education agents shouldn't forget seminar attendees. Use CRM for follow-up reminders for each student. How does your agency track students right now?",
 cap_mg='Education agent-nin seminar pakekkunavare marakaru. CRM use cheyyunna oru student-ilayum follow-up reminder kithum. Ninge agency ipole entha rithiyil students track cheyyum?')

duo('crd045', 'service_business', 'B', 'shop', 'വെബ്സൈറ്റ് ഫോം വന്നവർ ഫോൺ ചെയ്തില്ലേ?', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റിൽ ഫോം ഫില്ലാപ്പിച്ചവർക്ക് വിളിക്കാൻ മറന്നു.'), ('V', 'V', 'ബിനൂ, എക്സലിൽ നോക്കിയാൽ കാണില്ലേ?'), ('A', 'A', 'CRM-ൽ വെബ്സൈറ്റ് ഫോം ഡാറ്റ ഓട്ടോമാറ്റിക് വരണം.'), ('V', 'wide', 'ഡാറ്റ ഒരിടത്ത്, ഫോൺ ചെയ്യാനുള്ള ഓർമ്മ ഒരിടത്ത്.')],
 'ഓട്ടോമാറ്റിക് ഡാറ്റ\nമനസാധനം', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസിൽ വെബ്സൈറ്റ് ഫോം വന്നവരെ മറക്കരുത്. CRM സിസ്റ്റം വെബ്സൈറ്റ് ഡാറ്റ ഓട്ടോമാറ്റിക് സിംഗിൾ പ്ലേസിൽ കൊണ്ടുവരും. നിങ്ങളുടെ വെബ്സൈറ്റ് ഫോം ഡാറ്റ എവിടെയാണ് സേവ് ചെയ്യുന്നത്?',
 cap_en="In service business, don't forget website form submissions. CRM system auto-synchronizes website data to a single place. Where are you saving your website form data?",
 cap_mg='Service business-il website form vannavare marakaru. CRM system website data automatic single place-il konthuvaram. Ninge website form data evide save cheyyunnu?')
