# insta: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd102', 'coach', 'A', 'classroom', 'ഓട്ടോമേഷൻ നിയമാനുസൃതമാണോ?', [('A', 'wide', 'ആദർശേ, എന്റെ കുറോസുകൾക്കായി ഡിഎം വന്നാൽ എങ്ങനെ മറുപടി നൽകും?'), ('V', 'V', 'നിമ്മീ, ഔദ്യോഗിക ആപി ഉപയോഗിച്ച് ഓട്ടോമേറ്റഡ് റിപ്ലൈ സെറ്റ് ചെയ്യാം.'), ('A', 'A', 'അത് നിയമാനുസൃതമാണോ? അക്കൗണ്ട് ബാൻ ആകില്ലേ?'), ('V', 'wide', 'അതെ, ഔദ്യോഗിക മാർഗ്ഗമായതുകൊണ്ട് സുരക്ഷിതമാണ്. അനധികൃത ബോട്ടുകൾ ഒഴിവാക്കുക.'), ('A', 'A', 'അതെ, അനധികൃത ബോട്ടുകൾ അക്കൗണ്ട് വിശ്രമിപ്പിക്കും. ഞാൻ ശ്രദ്ധിക്കാം.'), ('V', 'V', 'ശരി. ഔദ്യോഗിക ടൂളുകൾ മാത്രം ഉപയോഗിക്കുക.'), ('A', 'wide', 'നന്ദി. ഞാൻ ഔദ്യോഗിക ടൂൾ പരിഗണിക്കാം.')],
 'ഔദ്യോഗിക മാർഗ്ഗം\nസുരക്ഷിതമാണ്', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ നിയമാനുസൃതമാണോ എന്ന് മനസ്സിലാക്കുക. ഔദ്യോഗിക ആപി ഉപയോഗിക്കുക, അനധികൃത ബോട്ടുകൾ ഒഴിവാക്കുക. നിങ്ങളുടെ കോച്ചിംഗ് ബിസിനസിൽ ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='Understand if Instagram automation is legal. Use official API, avoid unofficial bots. Are you using automation in your coaching business?',
 cap_mg='Instagram automation niyamamsukrithamaano ennu manasillaakkuk. Official API usepochi, anadhikruth bots ozivakkuk. Neengude coaching business-il automation usepochirundoo?')
