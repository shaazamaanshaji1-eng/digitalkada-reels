# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd234', 'delivery_business', 'A', 'teashop', 'ആപ്പ് നിർമ്മാണ സമയം\nഎങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'വിഷ്ണൂ, ഒരു ആപ്പ് ചെയ്തു കിട്ടാൻ എത്ര ദിവസം എടുക്കും?'), ('V', 'V', 'അനൂ, അത് ആപ്പിൽ എത്ര പേജുകളും ഫീച്ചറുകളും ഉണ്ടെന്നതിനെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'ഫീച്ചറുകൾ കൂടിയാൽ സമയം കൂടുമോ?'), ('V', 'wide', 'അതെ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേയോ ലൈവ് ട്രാക്കിംഗോ ഉണ്ടെങ്കിൽ സമയം മാറും.'), ('V', 'V', 'ഡിസൈൻ എത്രത്തോളം സങ്കീർണ്ണമാണെന്നതും പ്രധാനമാണ്.'), ('A', 'wide', 'അപ്പോൾ ഓരോ പ്രോജക്ടിനും സമയം വ്യത്യാസപ്പെടും അല്ലേ?')],
 'ഫീച്ചറുകൾ നോക്കി\nസമയം പ്ലാൻ ചെയ്യൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ആപ്പ് നിർമ്മിക്കാൻ എടുക്കുന്ന സമയം എന്തിനെയൊക്കെ ആശ്രയിച്ചിരിക്കുന്നു? ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='What factors decide the time taken to build your business app? Share this video.',
 cap_mg='Ningalude business app nirmikkaan edukkunna samayam enthineyokke aashrayichirikkunnu? Ee video share cheyyoo.')

