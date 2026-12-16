# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd088', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ സെന്ററിൽ ബാച്ചുകൾ\nതിരിക്കാൻ ബുദ്ധിമുട്ടുന്നുണ്ടോ?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിൽ ഓരോ ബാച്ചിലും കുട്ടികളെ ചേർക്കാൻ വലിയ പാടാണ്.'), ('V', 'V', 'നിമ്മീ, സ്ലോട്ട് ബുക്കിംഗ് സിസ്റ്റം ഉണ്ടെങ്കിൽ അത് എളുപ്പമാക്കാം.'), ('A', 'A', 'കുട്ടികൾക്ക് ബാച്ച് സ്വയം തിരഞ്ഞെടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും. ഓരോ ബാച്ചിലും എത്ര സീറ്റ് ഉണ്ടെന്ന് അവർക്ക് കാണാൻ കഴിയും.'), ('V', 'V', 'സീറ്റ് നിറഞ്ഞാൽ പിന്നെ ആ ബാച്ചിലേക്ക് ആർക്കും ബുക്ക് ചെയ്യാൻ പറ്റില്ല.'), ('A', 'wide', 'അപ്പോൾ ലിസ്റ്റ് തയ്യാറാക്കാൻ പേപ്പറും പേനയും വേണ്ടല്ലോ.')],
 'ബാച്ചുകൾ ക്രമീകരിക്കാൻ\nസ്ലോട്ട് ബുക്കിംഗ്', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ച് മാനേജ്\u200cമെന്റ് ഇനി എളുപ്പമാക്കാം. കുട്ടികൾക്ക് ഓൺലൈനായി ബാച്ചുകൾ സെലക്ട് ചെയ്യാൻ സൗകര്യം ഒരുക്കാം. കൂടുതൽ അറിയണോ?',
 cap_en='Manage tuition batches easily with slot booking. Let students choose their preferred time online and avoid overbooking. Is your tuition center ready for this?',
 cap_mg='Tuition centeril batch manage cheyyan slot booking upayogikkam. Batch thiriyan ulla budhimuttu ozhivakkam. Ithu ningalkku upayogappedumo?')

duo('bkd089', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേയിൽ ഡബിൾ ബുക്കിംഗ്\nവരാതിരിക്കാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ജെയ്സൺ, ഒരേ മുറി രണ്ടുപേർക്ക് ബുക്ക് ആയി പോകുന്നു. വലിയ പ്രശ്നമാണ്.'), ('V', 'V', 'നീതൂ, ഒരു സെൻട്രൽ ബുക്കിംഗ് കലണ്ടർ വെച്ചാൽ ഇത് ഒഴിവാക്കാം.'), ('A', 'A', 'എല്ലാ സൈറ്റിലെയും ബുക്കിംഗ് അതിൽ വരുമോ?'), ('V', 'wide', 'വരും. ഒരു സ്ഥലത്ത് ബുക്കിംഗ് നടന്നാൽ ഉടനെ ആ റൂം മറ്റുള്ളവർക്ക് ബ്ലോക്ക് ആകും.'), ('V', 'V', 'നമ്മുടെ സ്റ്റാഫിന്റെ കലണ്ടറും ഇതിലൂടെ മാനേജ് ചെയ്യാം.'), ('A', 'wide', 'ഇനി മുതൽ കൺഫ്യൂഷൻ ഇല്ലാതെ റൂം കൊടുക്കാം.')],
 'ഡബിൾ ബുക്കിംഗ് ഒഴിവാക്കാൻ\nസിങ്ക് ചെയ്ത കലണ്ടർ', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഹോംസ്റ്റേകളിൽ ഡബിൾ ബുക്കിംഗ് വരുന്നത് ഒഴിവാക്കാൻ ഒരു പ്രൊഫഷണൽ ബുക്കിംഗ് സിസ്റ്റം സഹായിക്കും. നിങ്ങളുടെ റൂമുകൾ കൃത്യമായി മാനേജ് ചെയ്യാം. സംശയമുണ്ടോ?',
 cap_en='Avoid double bookings in your homestay with a synchronized calendar system. Manage all your room bookings in one place efficiently. Want to know more?',
 cap_mg='Homestayil double booking ozhivakkan central calendar system venam. Room booking correct aayi manage cheyyam. Ningalkku ithu avashyamundo?')

duo('bkd091', 'salon', 'B', 'shop', 'സലൂണിൽ സ്റ്റാഫിന്റെ ഡ്യൂട്ടി\nഓൺലൈനായി നിയന്ത്രിക്കാമോ?', [('A', 'wide', 'സുരേഷേ, ഓരോ സ്റ്റാഫിനും എത്ര ബുക്കിംഗ് ഉണ്ടെന്ന് നോക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ബിനൂ, ബുക്കിംഗ് സിസ്റ്റത്തിൽ ഓരോ സ്റ്റാഫിനും പ്രത്യേകം കലണ്ടർ സെറ്റ് ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ അവർക്ക് വരുന്ന ബുക്കിംഗ് അവർക്ക് തന്നെ കാണാമോ?'), ('V', 'wide', 'അതെ, ആർക്കൊക്കെ ഏത് സമയത്താണ് വർക്ക് ഉള്ളതെന്ന് ക്ലിയർ ആയി അറിയാം.'), ('V', 'V', 'ഷോപ്പിലെ തിരക്ക് നിയന്ത്രിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് ഉണ്ടെങ്കിൽ ഷോപ്പിൽ ഞാൻ എപ്പോഴും ഇരിക്കേണ്ടി വരില്ലല്ലോ.')],
 'സ്റ്റാഫ് മാനേജ്\u200cമെന്റിന്\nബുക്കിംഗ് സിസ്റ്റം', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂണിലെ സ്റ്റാഫിന്റെ വർക്ക് കൃത്യമായി വീതിച്ചു നൽകാൻ ബുക്കിംഗ് സിസ്റ്റം സഹായിക്കും. തിരക്ക് കുറയ്ക്കാനും ബിസിനസ് മെച്ചപ്പെടുത്താനും ഇത് നല്ലതാണ്. എങ്ങനെയുണ്ട്?',
 cap_en="Manage your salon staff schedules with an online booking system. Track bookings for each employee and optimize your shop's performance. Want this setup?",
 cap_mg='Salonil staffinte work manage cheyyan booking system nallathaanu. Oro staffinum ulla booking clear aayi ariyam. Ningalude shopil ithu undo?')

