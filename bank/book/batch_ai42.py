# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd174', 'salon', 'A', 'shop', 'നോ-ഷോ കുറയ്ക്കാൻ\nറിമൈൻഡർ കൊടുക്കാമോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ആളുകൾ ബുക്ക് ചെയ്തിട്ട് വരാതിരിക്കുന്നത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'ബിനൂ, ഓട്ടോമാറ്റിക് റിമൈൻഡർ മെസ്സേജുകൾ അയച്ചാൽ നോ-ഷോ ഒരുപാട് കുറയ്ക്കാം.'), ('A', 'A', 'അപ്പോയിന്റ്മെന്റ് സമയത്തിന് മുൻപ് അയക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'കൃത്യ സമയത്തിന് മുൻപ് കസ്റ്റമർക്ക് നോട്ടിഫിക്കേഷൻ മെസ്സേജ് എത്തും.'), ('V', 'V', 'വരാൻ പറ്റാത്തവർക്ക് മുൻകൂട്ടി ക്യാൻസൽ ചെയ്യാനുള്ള ഓപ്ഷനും നൽകാം.'), ('A', 'wide', 'എന്നാൽ സലൂൺ സമയം വെറുതെ നഷ്ടപ്പെടില്ല.')],
 'റിമൈൻഡർ നൽകി നോ-ഷോ കുറക്കാം\nസലൂൺ സമയം ലാഭിക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂണുകളിൽ ബുക്ക് ചെയ്തിട്ട് വരാത്ത അവസ്ഥ ഒഴിവാക്കാൻ റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. കസ്റ്റമർക്ക് സമയത്തിന് മുൻപ് മെസ്സേജ് എത്തുന്നതോടെ നോ-ഷോ കുറയും. വിവരങ്ങൾക്ക് മെസ്സേജ് അയക്കൂ.',
 cap_en='Reduce salon no-shows by sending automatic reminders to clients. Let them confirm or cancel ahead of time smoothly.',
 cap_mg='Salon-il booking kazhinju aalkkaar varaatha avastha kurakkaam. Automatic reminder messages vazhi samayam laabhikkaam.')

duo('bkt178', 'homestay', 'A', 'teashop', '3 കാര്യം: ബുക്കിംഗ്\nസിസ്റ്റം ചെയ്യും മുൻപ്', [('A', 'wide', 'വിഷ്ണൂ, ഒരു ബുക്കിംഗ് സിസ്റ്റം നിർമ്മിക്കും മുൻപ് എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, ആദ്യം നിങ്ങളുടെ സ്ലോട്ട് സമയവും ജീവനക്കാരുടെ കലണ്ടറും വ്യക്തമായി തീരുമാനിക്കുക.'), ('A', 'A', 'ക്യാൻസലേഷൻ രീതികളും അഡ്വാൻസ് തുകയും നോക്കണമോ?'), ('V', 'wide', 'അതെ, ക്യാൻസലേഷൻ റൂളുകളും അഡ്വാൻസ് പേമെന്റ് വേണമോ എന്നതും ഉറപ്പിക്കണം.'), ('V', 'V', 'ഈ ആവശ്യങ്ങൾ ആണ് സിസ്റ്റത്തിന്റെ ആകെ ഘടനയും ചെലവും തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ഇവ മൂന്നും ആദ്യം തന്നെ പ്ലാൻ ചെയ്യാം.')],
 'ബുക്കിംഗ് സിസ്റ്റം ചെയ്യുന്നതിന്\nമുൻപ് ഇവ കൃത്യമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['book'][0], theme='tip',
 cap_ml='ബുക്കിംഗ് സിസ്റ്റം നിർമ്മിക്കുന്നതിന് മുൻപ് സ്ലോട്ട് സമയം, ജീവനക്കാരുടെ കലണ്ടർ, ക്യാൻസലേഷൻ റൂളുകൾ എന്നിവ വ്യക്തമായി പ്ലാൻ ചെയ്യണം. കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to decide before building a booking system: slot length, staff calendars, and cancellation policies. Send us a message to know more.',
 cap_mg='Booking system cheyyum munpu ee 3 karyangal thirumaanickoo. Slot length, staff calendars, cancellation rules.')

