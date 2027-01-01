# fix: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd230', 'slow_website', 'A', 'teashop', 'ഫോൺ നമ്പർ മാറ്റാൻ\nസൈറ്റിൽ ലോഗിൻ കിട്ടുന്നില്ലേ?', [('A', 'wide', 'വിഷ്ണൂ, കമ്പനി ഫോൺ നമ്പർ മാറി, പക്ഷെ വെബ്സൈറ്റിൽ തിരുത്താൻ പറ്റുന്നില്ല.'), ('V', 'V', 'അനൂ, അഡ്മിൻ പാനൽ ലോഗിൻ ഉണ്ടെങ്കിൽ മിനിറ്റുകൾ കൊണ്ട് മാറ്റാം.'), ('A', 'A', 'ഡെവലപ്പറെ കിട്ടുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ഡൊമെയ്ൻ അക്സസ് ഉണ്ടെങ്കിൽ ലോഗിൻ റീസെറ്റ് ചെയ്യാൻ സാധിക്കും.'), ('V', 'V', 'അഡ്രസ്സും ഫോൺ നമ്പറും എപ്പോഴും അപ്-ടു-ഡേറ്റ് ആയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ആദ്യം ലോഗിൻ അക്സസ് ശരിയാക്കാൻ നോക്കട്ടെ.')],
 'വിവരങ്ങൾ കൃത്യമാക്കൂ\nകസ്റ്റമറെ നേടൂ', topics.CTAS['fix'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിലെ കോൺടാക്റ്റ് വിവരങ്ങൾ കൃത്യമാണെന്ന് ഉറപ്പ് വരുത്തൂ. വെബ്സൈറ്റ് റീഡിസൈൻ ചെയ്യാൻ FIX എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep your business contact details updated on your website. Comment FIX to update or redesign your site.',
 cap_mg='Website-ile phone number-um address-um correct aayi maintain cheyyu. Website updates-n FIX enn comment cheyyu.')
