# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd077', 'clinic', 'A', 'office', 'ക്ലിനിക്കിൽ ആളുകൾ വരാതിരിക്കുന്നത് \nഎങ്ങനെ കുറയ്ക്കാം?', [('A', 'wide', 'രാഹുലേ, ഡോക്ടറെ കാണാൻ ബുക്ക് ചെയ്തിട്ട് പലരും വരാറില്ല, ഇത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'നേഹേ, അപ്പോയിന്റ്മെന്റ് എടുത്തവർക്ക് കൃത്യമായ റിമൈൻഡർ അയച്ചാൽ ഇത് കുറയ്ക്കാം.'), ('A', 'A', 'ഓരോരുത്തരെയും വിളിച്ച് ഓർമ്മിപ്പിക്കാൻ പ്രായോഗികമായി ബുദ്ധിമുട്ടാണ്.'), ('V', 'wide', 'ബുക്കിംഗ് സിസ്റ്റം ഉണ്ടെങ്കിൽ ഫോൺ വിളിക്കാതെ തന്നെ മെസ്സേജ് അയക്കാം.'), ('V', 'V', 'ചികിത്സയുടെ തലേദിവസമോ മണിക്കൂറുകൾക്ക് മുൻപോ ഇത് ഓട്ടോമാറ്റിക്കായി നടക്കും.'), ('A', 'wide', 'എങ്കിൽ ക്ലിനിക്കിലെ തിരക്കും കൃത്യമായി മാനേജ് ചെയ്യാൻ പറ്റുമല്ലോ.')],
 'റിമൈൻഡർ നൽകൂ \nനോ ഷോ കുറയ്ക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='ക്ലിനിക്കുകളിൽ അപ്പോയിന്റ്മെന്റ് എടുത്ത ശേഷം ആളുകൾ വരാതിരിക്കുന്നത് വലിയൊരു പ്രശ്നമാണ്. ഓട്ടോമാറ്റിക് റിമൈൻഡർ മെസ്സേജുകൾ വഴി ഇത് ഒരു പരിധിവരെ തടയാം. നിങ്ങളുടെ ക്ലിനിക്കിന് ഒരു ബുക്കിംഗ് സിസ്റ്റം ആവശ്യമാണോ?',
 cap_en='Reduce no-shows in your clinic with automated reminders. A booking system helps you manage patient flow efficiently without manual calls. Need a system for your clinic?',
 cap_mg='Clinic-il appointment eduthittu aalukal varathirunnittu undo? Automatic reminders vazhi ithu pariharikkam. Ningalkku oru booking system aavashyam undo?')

duo('bkd078', 'salon', 'A', 'shop', 'സലൂണിൽ ഫോൺ വഴി ബുക്കിംഗ് \nഎടുത്ത് മടുത്തോ?', [('A', 'wide', 'സുരേഷേ, ജോലിക്കിടയിൽ ഓരോ മിനിറ്റിലും ബുക്കിംഗിനായി ഫോൺ വരുന്നത് വലിയ ശല്യമാണ്.'), ('V', 'V', 'ബിനൂ, കസ്റ്റമേഴ്സിന് തന്നെ ഓൺലൈനായി സ്ലോട്ട് തിരഞ്ഞെടുക്കാൻ സൗകര്യം നൽകിക്കൂടെ?'), ('A', 'A', 'അപ്പോൾ സ്റ്റാഫിന്റെ ഒഴിവ് എങ്ങനെ അവർ അറിയും?'), ('V', 'wide', 'ഓരോ സ്റ്റാഫിന്റെയും കലണ്ടർ ഇതിൽ സെറ്റ് ചെയ്യാൻ സാധിക്കും.'), ('V', 'V', 'ബുക്ക് ചെയ്ത ഉടനെ നിങ്ങൾക്ക് നോട്ടിഫിക്കേഷൻ കിട്ടും, ഡയറിയിൽ എഴുതേണ്ടതില്ല.'), ('A', 'wide', 'ഇത് നല്ലതാണല്ലോ, ഇനി സമാധാനമായി ജോലി ചെയ്യാമെന്ന് തോന്നുന്നു.')],
 'ഫോൺ ബുക്കിംഗ് ഒഴിവാക്കൂ \nസമയം ലാഭിക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂണുകളിൽ ജോലിത്തിരക്കിനിടയിൽ ഫോൺ കോളുകൾ അറ്റൻഡ് ചെയ്യുന്നത് ബുദ്ധിമുട്ടാണോ? ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വഴി കസ്റ്റമേഴ്സിന് തന്നെ സമയം തിരഞ്ഞെടുക്കാം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് എങ്ങനെ തുടങ്ങാം?',
 cap_en='Tired of attending phone calls for salon bookings? Let customers choose their slots online based on staff availability. Want to know more about this?',
 cap_mg='Salon-il joli thirakkinu idayil booking calls varunnundo? Online slot booking vazhi ithu maza cheyyam. Ningalude business-il ithu engane thudangam?')

duo('bkd079', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ സെന്ററിൽ ബാച്ചുകൾ \nമാനേജ് ചെയ്യാൻ പ്രയാസമാണോ?', [('A', 'wide', 'ആദർശേ, പല ബാച്ചുകളിലായി കുട്ടികൾ വരുമ്പോൾ സ്ലോട്ടുകൾ മാറിപ്പോകുന്നു.'), ('V', 'V', 'നിമ്മീ, ഓരോ ബാച്ചിലും എത്ര സീറ്റ് ഉണ്ടെന്ന് മുൻകൂട്ടി നിശ്ചയിച്ച് ബുക്കിംഗ് നൽകാം.'), ('A', 'A', 'അപ്പോൾ ഒരു ബാച്ച് നിറഞ്ഞാൽ ബാക്കിയുള്ളവർക്ക് ബുക്ക് ചെയ്യാൻ പറ്റില്ലേ?'), ('V', 'wide', 'അതെ, ലിമിറ്റ് കഴിഞ്ഞാൽ ആ സ്ലോട്ട് തനിയെ ക്ലോസ് ആകും.'), ('V', 'V', 'ടീച്ചർമാരുടെ അവധി ദിവസങ്ങൾ ഇതിൽ നേരത്തെ മാർക്ക് ചെയ്യാനും പറ്റും.'), ('A', 'wide', 'എങ്കിൽ കൺഫ്യൂഷൻ ഒഴിവാക്കി ബാച്ചുകൾ കൃത്യമായി കൊണ്ടുപോകാം.')],
 'ബാച്ചുകൾ എളുപ്പമാക്കൂ \nസിസ്റ്റം മാറ്റൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ച് മാനേജ്\u200cമെന്റ് ഇനി എളുപ്പമാക്കാം. ഓരോ സ്ലോട്ടിലും കുട്ടികളുടെ എണ്ണം നിയന്ത്രിക്കാനും ടീച്ചർമാരുടെ സമയം ക്രമീകരിക്കാനും ഡിജിറ്റൽ സിസ്റ്റം സഹായിക്കും. കൂടുതൽ അറിയണോ?',
 cap_en='Manage tuition batches effortlessly with a digital booking system. Set limits for each slot and avoid overbooking. Do you need a system for your tuition center?',
 cap_mg='Tuition center-ile batch management ini eluppamakkaam. Digital system vazhi seat limits set cheyyam. Kooduthal ariyanamo?')

duo('bkd080', 'homestay', 'A', 'hotellobby', 'ഹോംസ്റ്റേയിൽ അഡ്വാൻസ് പേമെന്റ് \nഎടുക്കുന്നത് എന്തിനാണ്?', [('A', 'wide', 'ജെയ്സൺ, ബുക്കിംഗ് സമയത്ത് തന്നെ പൈസ ചോദിച്ചാൽ ഗസ്റ്റ് വരുമോ എന്ന് പേടിയുണ്ട്.'), ('V', 'V', 'നീതൂ, അവസാന നിമിഷം ഗസ്റ്റ് വരാതിരുന്നാൽ ആ റൂം മറ്റൊരാൾക്ക് കൊടുക്കാൻ പറ്റില്ലല്ലോ.'), ('A', 'A', 'അത് ശരിയാണ്, പേമെന്റ് പോളിസി എങ്ങനെ തീരുമാനിക്കണം?'), ('V', 'wide', 'ക്യാൻസലേഷൻ റൂൾസ് നേരത്തെ തന്നെ വെബ്സൈറ്റിൽ കാണിക്കണം.'), ('V', 'V', 'ഇത് നോ-ഷോ കുറയ്ക്കാനും സീരിയസ് ആയ ഗസ്റ്റുകളെ കിട്ടാനും സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ബിസിനസ് സേഫ് ആകാൻ ഇത് അത്യാവശ്യമാണ്.')],
 'അഡ്വാൻസ് പോളിസി \nബിസിനസ് സുരക്ഷ', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഹോംസ്റ്റേ ബിസിനസ്സിൽ നോ-ഷോ വലിയൊരു നഷ്ടമാണ്. കൃത്യമായ അഡ്വാൻസ് പേമെന്റ് പോളിസി ഉണ്ടെങ്കിൽ ഈ റിസ്ക് കുറയ്ക്കാം. നിങ്ങളുടെ ഹോംസ്റ്റേയ്ക്ക് ഒരു വെബ്സൈറ്റ് ആവശ്യമാണോ?',
 cap_en='Avoid losses in your homestay business with a clear advance payment policy. It ensures you get serious guests and reduces cancellations. Need a website for your homestay?',
 cap_mg='Homestay business-il no-show namshtam aanu. Advance payment policy undenkil ithu thadayunnu. Ningalude homestay-kku website aavashyam undo?')

duo('bkd081', 'consultant', 'A', 'gulfoffice', 'കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് \nഅത്യാവശ്യമാണോ?', [('A', 'wide', 'ആസിഫേ, ഞാൻ നേരിട്ട് ഫോണിലൂടെ ആണല്ലോ സമയം നൽകാറുള്ളത്.'), ('V', 'V', 'ഷഹാനേ, നിങ്ങൾ ബിസി തിരക്കിലായിരിക്കുമ്പോൾ വിളിക്കുന്നവർക്ക് സമയം നൽകാൻ പറ്റില്ലല്ലോ.'), ('A', 'A', 'അതിന് സൊല്യൂഷൻ എന്താണ്?'), ('V', 'wide', 'നിങ്ങളുടെ അവൈലബിൾ സ്ലോട്ടുകൾ ഒരു പേജിൽ നൽകിയാൽ അവർക്ക് ഇഷ്ടമുള്ളത് എടുക്കാം.'), ('V', 'V', 'ഓരോ മീറ്റിംഗിനും എത്ര സമയം വേണമെന്ന് നിങ്ങൾക്ക് മുൻകൂട്ടി തീരുമാനിക്കാം.'), ('A', 'wide', 'എങ്കിൽ വെറുതെ ഫോൺ വിളിച്ച് സമയം കളയേണ്ടി വരില്ലല്ലോ.')],
 'സമയം ലാഭിക്കൂ \nസ്ലോട്ട് നൽകൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='കൺസൾട്ടന്റുമാർക്ക് അവരുടെ സമയം ഫലപ്രദമായി വിനിയോഗിക്കാൻ ഓൺലൈൻ ബുക്കിംഗ് സഹായിക്കുന്നു. ഫോൺ കോളുകൾ കുറച്ച് മീറ്റിംഗുകളിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കാം. നിങ്ങളുടെ ബിസിനസ് ഡിജിറ്റൽ ആക്കണോ?',
 cap_en='Consultants can manage their time better with online slot booking. Focus more on meetings and less on scheduling calls. Ready to digitize your consulting business?',
 cap_mg='Consultants-inu online booking vazhi samayam labhikkam. Phone calls kurachu meetings-il dhrishti kendrikkaam. Ningalude business digital aakkanamo?')
