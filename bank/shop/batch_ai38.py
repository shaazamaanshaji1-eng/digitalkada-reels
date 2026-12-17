# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd175', 'handmade_seller', 'A', 'teashop', 'ഓർഡറുകൾ ദിവസവും\nആര് മാനേജ് ചെയ്യും?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഒക്കെ റെഡി ആയി, പക്ഷെ ഓർഡറുകൾ നോക്കാൻ സമയമില്ല.'), ('V', 'V', 'അനൂ, ഓർഡറുകൾ ദിവസവും നോക്കിയില്ലെങ്കിൽ കസ്റ്റമേഴ്സ് മോശം അഭിപ്രായം പറയും.'), ('A', 'A', 'അതിന് ഒരാളെ നിർത്തുന്നത് വലിയ കാര്യമാണല്ലോ?'), ('V', 'wide', 'സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യാനും പാക്കിംഗ് നോക്കാനും ഒരാൾ വേണം.'), ('V', 'V', 'നിങ്ങളുടെ ബിസിനസ്സ് രീതി അനുസരിച്ച് വേണം ഇത് തീരുമാനിക്കാൻ.'), ('A', 'wide', 'ശരിയാണ്, ബിസിനസ്സ് തുടങ്ങുന്നതിന് മുൻപ് ഇത് ആലോചിക്കേണ്ടതായിരുന്നു.')],
 'ഓർഡർ മാനേജ്മെന്റ്\nഏറ്റവും പ്രധാനം', topics.CTAS['shop'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പിലെ ഓർഡറുകൾ കൃത്യസമയത്ത് കൈകാര്യം ചെയ്യുന്നുണ്ടോ? വെബ്സൈറ്റ് ഡിസൈൻ പോലെ തന്നെ പ്രധാനമാണ് ഓർഡർ മാനേജ്മെന്റ്. നിങ്ങൾ ഇത് എങ്ങനെയാണ് ചെയ്യുന്നത്?',
 cap_en='Are you managing your online shop orders on time? Order management is as important as website design. How do you handle your daily orders?',
 cap_mg='Ningalude online shop-ile orders krithya samayathu handle cheyyunnundo? Website design pole thanne pradhanamanu order management. Ningal ithu enganeya cheyyunnath?')

