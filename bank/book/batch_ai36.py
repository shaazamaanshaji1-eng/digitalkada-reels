# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd151', 'salon', 'B', 'shop', 'സലൂണിൽ നോ-ഷോ കുറയ്ക്കാൻ\nറിമൈൻഡർ സഹായിക്കുമോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് പലരും വരാതിരിക്കുന്നത് വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ബിനൂ, അതിന് ഓട്ടോമാറ്റിക് റിമൈൻഡർ അയക്കുന്ന രീതി പരീക്ഷിച്ചു നോക്കൂ.'), ('A', 'A', 'അതെങ്ങനെയാണ് വർക്ക് ചെയ്യുന്നത്?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്തിന് മുൻപ് കസ്റ്റമർക്ക് ഒരു മെസേജ് പോകും, അത് അവരെ ഓർമ്മിപ്പിക്കും.'), ('V', 'V', 'ക്യാൻസലേഷൻ നിയമങ്ങൾ കൂടി വെച്ചാൽ ഇത്തരം കാര്യങ്ങൾ ഒരു പരിധി വരെ കുറയ്ക്കാം.'), ('A', 'wide', 'അത് ശരിയാണ്, ആളുകൾ വരാത്തത് കാരണം സമയം വെറുതെ പോകില്ലല്ലോ.')],
 'റിമൈൻഡർ നൽകൂ\nനോ-ഷോ കുറയ്ക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ ബിസിനസ്സിൽ ബുക്കിംഗ് കഴിഞ്ഞ് ആളുകൾ വരാതിരിക്കുന്നത് ഒഴിവാക്കാൻ റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. വെബ്സൈറ്റ് വഴി ഇത് എളുപ്പത്തിൽ ചെയ്യാം. നിങ്ങളുടെ സലൂണിൽ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Reduce no-shows in your salon with automated reminders. A booking website can send alerts to customers. Have you tried this for your Kerala business?',
 cap_mg='Salon business-il no-show kurakkan reminder system sahayikkum. Website vazhi ithu nalkam. Ningalude salon-il ithu undo?')
