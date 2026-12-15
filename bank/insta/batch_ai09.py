# insta: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd034', 'restaurant', 'A', 'cafe', 'ഫോളോ ലൈക്ക് ബോട്ടുകൾ അപകടമാണോ', [('A', 'wide', 'റോഷാ, എന്റെ റസ്റ്റോറന്റിന്റെ ഫോളോവേഴ്സ് കൂട്ടാൻ ബോട്ട് ഉപയോഗിക്കാൻ വയ്യോ?'), ('V', 'V', 'ആൽവിനേ, അപകടം, അത് ഇൻസ്റ്റഗ്രാമിന്റെ നിയമങ്ങൾ ലംഘിക്കുന്നു.'), ('A', 'A', 'എന്തെങ്കിലും പെൻഡിംഗ് ആകും വേണ്ടോ?'), ('V', 'wide', 'അക്കൗണ്ട് ശാശ്വാതമായി മൂടപ്പെടാനോ, റിച്ച് വ്യൂ കുറയാനോ സാധ്യതയുണ്ട്.'), ('A', 'A', 'എന്റെ കസ്റ്റമർമാർ കാണും മുൻപ് അത് സംഭവിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'അതെ, അക്കൗണ്ട് ബ്ലോക്ക് ആകുമ്പോൾ നിങ്ങളുടെ ബ്രാൻഡ് ട്രസ്റ്റ് ക്ഷയിക്കും.'), ('A', 'wide', 'അപ്പോൾ ഞാൻ ഇത് ഉപയോഗിക്കാൻ പോകില്ല.')],
 'അക്കൗണ്ട് തളർന്നാൽ\nബ്രാൻഡ് നഷ്ടം', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഫോളോ ലൈക്ക് ബോട്ടുകൾ ഉപയോഗിക്കുന്നത് അക്കൗണ്ടിന് അപകടമാണ്. ഇൻസ്റ്റഗ്രാം അക്കൗണ്ടുകൾ ബ്ലോക്ക് ചെയ്യാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ കസ്റ്റമർമാർ കാണും മുൻപ് ഇത് ഓർക്കണം.',
 cap_en='Using follow/like bots is risky for your account. Instagram may block your account. Remember this before your customers see it.',
 cap_mg='Follow like bots use cheyyum account-ku apadam. Instagram account block cheyyum sadhyayam. Neenga customers kanum muppu ee orkkam.')

duo('igd036', 'coach', 'B', 'home', 'രാത്രി വന്നവർക്ക് റിപ്ലൈ എങ്ങനെ', [('A', 'wide', 'അരുണേ, എന്റെ കോച്ചിംഗ് സെഷനിൽ രാത്രി വന്നവർക്ക് റിപ്ലൈ എങ്ങനെ?'), ('V', 'V', 'സ്നേഹേ, ഓട്ടോമേറ്റഡ് DM ഉപയോഗിച്ച് രാത്രിയും മറുപടി അയക്കാം.'), ('A', 'A', 'എല്ലാവർക്കും അത് അനുമതിയോ?'), ('V', 'wide', 'ഇല്ല, ആദ്യം DM അയച്ചവർക്ക് മാത്രം.'), ('A', 'A', 'എന്റെ പിൻഡഡ് പോസ്റ്റിൽ ഇത് വച്ചാൽ ഉപയോഗിക്കാമോ?'), ('V', 'V', 'അതെ, പിൻഡഡ് പോസ്റ്റിൽ DM ലിങ്ക് വച്ചാൽ ഉപയോഗിക്കാം.'), ('A', 'wide', 'അപ്പോൾ ഞാൻ ഇന്ന് തന്നെ ടെസ്റ്റ് ചെയ്യാം.')],
 'രാത്രി മറുപടി\nസൗകര്യം', topics.CTAS['insta'][0], theme='crm',
 cap_ml='രാത്രി വന്നവർക്ക് ഓട്ടോമേറ്റഡ് DM ഉപയോഗിച്ച് മറുപടി അയക്കാം. ആദ്യം DM അയച്ചവർക്ക് മാത്രം ഇത് അനുവദിക്കപ്പെടുന്നു. നിങ്ങളുടെ കോച്ചിംഗ് സെഷനിലും ഇത് ഉപയോഗിക്കാമോ?',
 cap_en='You can send automated DMs to people who message at night. It is only allowed for those who message first. Can you use this in your coaching session too?',
 cap_mg='Rathri vannavarku automated DM use cheyyum reply ayyaakam. First DM ayyaachavarku mattame ee anuvadikkppeyddu. Neenga coaching session-ilum ee use cheyyaamo?')
