# crm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd073', 'real_estate', 'B', 'office', 'വീട് കാണാൻ വന്നവരെ ഫോൺ ചെയ്യില്ലേ?', [('A', 'wide', 'രാഹുലേ, വീട് കാണാൻ വന്നവരെ ഫോൺ ചെയ്യില്ലേ?'), ('V', 'V', 'നേഹേ, അതെ, ഓരോ എൻക്വയറിന്റെയും നിലവിലെ അവസ്ഥ ഒരിടത്ത് സൂക്ഷിക്കണം.'), ('A', 'A', 'എക്സൽ സീറ്റിൽ വെച്ചിട്ടുണ്ട്, എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'പലരുടെയും ഫോൺ നമ്പറുകൾ മാറാം, അല്ലെങ്കിൽ ഞായറാഴ്ച മറന്നുപോകാം. സിആർഎം ഫോളോ അപ്പ് റിമൈണ്ടർ നൽകുന്നു.'), ('A', 'A', 'അവർക്കു വേണ്ടി കറൻറ് സ്റ്റാറ്റസ് കാണേണ്ടിയില്ലേ?'), ('V', 'V', "അതെ, 'കോൾഡ്', 'ക്വോട്ട് ചെയ്തു', 'വിൽപ്പന നടന്നു' എന്നിങ്ങനെ ക്ലിയർ ആയി കാണാം."), ('A', 'wide', 'അടുത്തവരെ വിളിക്കാൻ ഫോൺ നമ്പർ മറന്നുപോകരുത്.')],
 'എൻക്വയറി മറക്കരുത്\nസിആർഎം ഉപയോഗിക്കൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='രിയൽ എസ്റ്റേറ്റ് ബിസിനസ് ചെയ്യുന്നവർക്ക് സിആർഎം വളരെ പ്രധാനമാണ്. ഓരോ എൻക്വയറിന്റെയും നിലവിലെ അവസ്ഥ ഒരിടത്ത് സൂക്ഷിക്കാൻ സിആർഎം സഹായിക്കുന്നു. ഫോൺ നമ്പറുകൾ മറന്നുപോകുന്നത് ഒഴിവാക്കാൻ സിആർഎം ഉപയോഗിക്കൂ.\n\nനിങ്ങളുടെ ബിസിനസിൽ എൻക്വയറികൾ മറന്നുപോകാറുണ്ടോ?',
 cap_en="CRM is crucial for real estate businesses. It helps keep track of every enquiry's current status in one place. Use CRM to avoid forgetting phone numbers.\n\nDo you often forget enquiries in your business?",
 cap_mg='Real estate business-il CRM naadanma parayanam. Oru enquiry-nte current status oru sthalathu vechu konnakku CRM sahayam cheyyum. Phone number marnappokunna orivakku CRM use cheyyu.\n\nNingalude business-il enquiry enna marnappokaru undoo?')
