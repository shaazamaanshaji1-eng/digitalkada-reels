# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd180', 'creator_business', 'B', 'office', 'AI കൊണ്ട് ദിവസവുമുള്ള പോസ്റ്റ് എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, എല്ലാ ദിവസവും പോസ്റ്റ് ഇടാൻ സമയമില്ല.'), ('V', 'V', 'നേഹേ, എഐ ടൂളുകൾ ഉപയോഗിച്ച് ഇത് ഓട്ടോമേറ്റ് ചെയ്യാം.'), ('A', 'A', 'അതങ്ങനെയാണ് ചെയ്യുന്നത് ഒന്ന് പറയാമോ?'), ('V', 'wide', 'ഐഡിയകളും ക്യാപ്ഷനുകളും എഐ തയ്യാറാക്കും.'), ('V', 'V', 'ഒരു സിസ്റ്റം വഴി ഇവ ഷെഡ്യൂൾ ചെയ്ത് പോസ്റ്റ് ചെയ്യാം.'), ('A', 'wide', 'ഇത് വലിയൊരു സഹായം തന്നെയാകും.')],
 'എഐ സിസ്റ്റം വഴി\nപോസ്റ്റുകൾ എളുപ്പം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എല്ലാ ദിവസവും പോസ്റ്റുകൾ ഇടാൻ എഐ എങ്ങനെ സഹായിക്കും എന്ന് നോക്കാം. കണ്ടന്റ് പ്ലാൻ ചെയ്ത് ഷെഡ്യൂൾ ചെയ്യാൻ സിസ്റ്റം ഉപയോഗിക്കാം. ഈ രീതി പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='See how to post daily using AI automation. Content can be planned and scheduled easily. Have you tried this method for your business?',
 cap_mg='Ella divasavum post idan AI engane sahayikkum ennu nokkam. Content plan cheythu schedule cheyyan system upayogikkam. Ee reethi pareekshichittundo?')
