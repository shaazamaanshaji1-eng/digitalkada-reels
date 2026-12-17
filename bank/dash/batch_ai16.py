# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbt087', 'trader', 'B', 'shop', '3 കാര്യം:\nഡെയ്\u200cലി ഓണർ നോക്കേണ്ട കണക്കുകൾ', [('A', 'wide', 'സുരേഷേ, ഒരു ഷോപ്പ് ഓണർ എന്ന നിലയിൽ ദിവസവും ഞാൻ ഏതൊക്കെ കണക്കുകളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ: ഇന്നത്തെ ആകെ സെയിൽസ്, സ്റ്റോക്ക് ലെവൽ, പിന്നെ പുതിയ എൻക്വയറികൾ.'), ('A', 'A', 'ഇതൊക്കെ ഓരോ ദിവസവും ചോദിച്ചു മനസ്സിലാക്കാൻ പ്രായോഗികമായി പ്രയാസമാണ്.'), ('V', 'wide', 'അതിനാണ് ഒരു ബിസിനസ് ഡാഷ്ബോർഡ് സെറ്റ് ചെയ്യുന്നത്. ഇത് ഓട്ടോമാറ്റിക്കായി അപ്ഡേറ്റ് ആകും.'), ('V', 'V', 'ഡാറ്റ കൃത്യമായാൽ ബിസിനസിലെ നഷ്ടം ഒഴിവാക്കാനും ലാഭം കൂട്ടാനും എളുപ്പമാണ്.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായ കണക്കുകൾ ഉണ്ടെങ്കിൽ പേടിക്കാനില്ലല്ലോ.')],
 'കൃത്യമായ കണക്ക്\nവിജയിക്കുന്ന ബിസിനസ്', topics.CTAS['dash'][0], theme='tip',
 cap_ml='ബിസിനസ് ഓണർമാർ ദിവസവും ശ്രദ്ധിക്കേണ്ട പ്രധാന കണക്കുകൾ ഒരു ഡാഷ്ബോർഡിലൂടെ ലളിതമായി കാണാം. നിങ്ങളുടെ ബിസിനസ് ഡാറ്റ കൃത്യമാണോ? കൂടുതൽ അറിയാൻ താഴെ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Track the 3 most important numbers of your business daily with an automated dashboard. Keep your data accurate and grow your business. Message us for details.',
 cap_mg='Business owner daily nokkenda 3 numbers oru dashboard vazhi nallonam manassilaakkam. Ningalude business-il ithu undo? Ariyan message cheyyu.')
