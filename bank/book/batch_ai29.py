# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd127', 'homestay', 'A', 'hotellobby', 'ഹോംസ്റ്റേയിൽ നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ', [('A', 'wide', 'ജെയ്സൺ, ഹോംസ്റ്റേയിൽ നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ'), ('V', 'V', 'നീതൂ, ആളുകൾ ബുക്ക് ചെയ്തിട്ട് വരാത്തതാണ് നോ-ഷോ.'), ('A', 'A', 'ഇത് എങ്ങനെ കുറയ്ക്കാൻ സാധിക്കും?'), ('V', 'wide', 'കൃത്യമായ സമയത്ത് റിമൈൻഡർ അയക്കുക.'), ('V', 'V', 'ഇത് വഴി അതിഥികൾ സമയം മറക്കില്ല.'), ('A', 'wide', 'ഇത് വളരെ നല്ലൊരു രീതിയാണ്.')],
 'റിമൈൻഡറുകൾ അയച്ച്\nനോ-ഷോ ഒഴിവാക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ഹോംസ്റ്റേയിൽ നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ എങ്ങനെ സഹായിക്കും? അതിഥികൾ വരാതിരിക്കുന്ന പ്രശ്നം ഒഴിവാക്കാൻ ഇത് നോക്കൂ.',
 cap_en='How reminders reduce no-shows in homestays. See how to stop guests from missing their bookings.',
 cap_mg='Homestayil no-show kurakkaan reminder engane sahayamakkum? Guests varathirikkunna prashnam ozhivakkan id nokku.')

duo('bkd129', 'salon', 'A', 'shop', 'സലൂൺ സ്ലോട്ട് ബുക്കിംഗ് സെറ്റ് ചെയ്യാം', [('A', 'wide', 'സുരേഷേ, സലൂൺ സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ സെറ്റ് ചെയ്യാം?'), ('V', 'V', 'ബിനൂ, ആദ്യം സേവനങ്ങളും സമയവും നൽകുക.'), ('A', 'A', 'അഡ്വാൻസ് പേമെന്റ് എടുക്കണോ?'), ('V', 'wide', 'അത് പ്രൊജക്റ്റിന്റെ രീതി അനുസരിച്ച് തീരുമാനിക്കാം.'), ('V', 'V', 'കസ്റ്റമർക്ക് ലിങ്ക് വഴി ബുക്ക് ചെയ്യാം.'), ('A', 'wide', 'ഇത് വളരെ വ്യക്തമാണ്.')],
 'സലൂൺ ബുക്കിംഗ്\nഎളുപ്പമാക്കൂ ഇന്ന്', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ സെറ്റ് ചെയ്യാം? സേവനങ്ങളും സമയവും നൽകി കസ്റ്റമേഴ്സിന് ബുക്കിംഗ് എളുപ്പമാക്കൂ.',
 cap_en='How to set up salon slot booking. Make bookings easy for customers by adding services and timings.',
 cap_mg='Salon slot booking engane set cheyyam? Servicesum timeum nalki customers-nu booking eluppamakkku.')

duo('bkd130', 'tuition', 'A', 'classroom', 'ട്യൂഷൻ സെന്റർ സ്ലോട്ട് ബുക്കിംഗ് രീതി', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്റർ സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ? നോക്കാം.'), ('V', 'V', 'നിമ്മീ, വിദ്യാർത്ഥികൾക്ക് ബാച്ചുകൾ തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'ഇത് മാതാപിതാക്കൾക്ക് കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'അതെ, ലിങ്ക് വഴി സമയം പരിശോധിക്കാം.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും ക്ലാസുകൾ വ്യക്തമായി കാണാം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നോക്കാം.')],
 'ട്യൂഷൻ ബാച്ചുകൾ\nഓൺലൈനായി മാനേജ് ചെയ്യാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്റർ സ്ലോട്ട് ബുക്കിംഗ് രീതി. വിദ്യാർത്ഥികൾക്കും മാതാപിതാക്കൾക്കും ബാച്ചുകൾ തിരഞ്ഞെടുക്കാൻ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tuition centre slot booking method. Send this to a friend starting classes or managing students.',
 cap_mg='Tuition centre slot booking method. Students-num parents-num batches theredukkan id ayachu kodukku.')

