# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd110', 'tuition', 'B', 'office', 'ഫോണിൽ ബുക്കിംഗ് എടുത്ത് മടുത്തോ?\nപരിഹാരം ഇതാണ്', [('A', 'wide', 'രാഹുലേ, ട്യൂഷൻ സെന്ററിലെ എല്ലാ ബുക്കിംഗും ഫോണിൽ എടുത്ത് മടുത്തു.'), ('V', 'V', 'നേഹേ, എന്നാൽ വെബ്സൈറ്റ് വഴി സ്ലോട്ട് ബുക്കിംഗ് രീതിയിലേക്ക് മാറാം.'), ('A', 'A', 'അതെങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?'), ('V', 'wide', 'രക്ഷിതാക്കൾക്ക് ഒഴിവുള്ള സമയം കണ്ടു സ്വയം സ്ലോട്ട് തിരഞ്ഞെടുക്കാം.'), ('V', 'V', 'ഡാഷ്ബോർഡിൽ എല്ലാ ക്ലാസ് വിവരങ്ങളും ഒറ്റയിടത്ത് കാണാൻ സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് ഉടൻ സെറ്റ് ചെയ്യണം.')],
 'ഫോൺ വിളി കുറയ്ക്കാം\nഡിജിറ്റലായി ബുക്ക് ചെയ്യാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ട്യൂഷൻ സെന്ററുകൾ നടത്തുന്നവർ ഫോൺ വിളി കാരണം ബുദ്ധിമുട്ടാറുണ്ടോ? ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വെബ്സൈറ്റ് വഴി സമയം ലാഭിക്കാം. നിങ്ങളുടെ സെന്ററിന് ഇത് ആവശ്യമല്ലേ?',
 cap_en='Are you struggling with manual class bookings over phone calls? An online slot booking website can simplify scheduling for your tuition center. Want to set this up?',
 cap_mg='Tuition center-il booking call eduthu madutho? Online slot booking website vazhi samayam laabhibkaam. Ningalkkum ithu venamo?')

duo('bkd112', 'salon', 'A', 'teashop', 'സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ്\nഎങ്ങനെ ക്രമീകരിക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, സലൂൺ സർവീസുകൾക്ക് സ്ലോട്ട് ബുക്കിംഗ് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, ഓരോ സർവീസിനും ആവശ്യമായ സമയം വെബ്സൈറ്റിൽ സെറ്റ് ചെയ്യാം.'), ('A', 'A', 'സ്റ്റാഫിന്റെ ലഭ്യത എങ്ങനെ അറിയും?'), ('V', 'wide', 'ഓരോ സ്റ്റാഫിന്റെയും കലണ്ടർ ഇതിൽ വേറെയായി കണക്ട് ചെയ്യാം.'), ('V', 'V', 'ഉപഭോക്താക്കൾക്ക് ഒഴിവുള്ള സ്റ്റാഫിനെ കണ്ടു ബുക്ക് ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ സലൂണിൽ ഈ ഫീച്ചർ ഉടൻ വെക്കണം.')],
 'സലൂൺ സമയം ലാഭിക്കാം\nസ്ലോട്ട് ബുക്കിംഗ് നൽകാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ ബിസിനസിൽ സ്റ്റാഫിന്റെ സമയവും സർവീസും ഡിജിറ്റലായി ബുക്ക് ചെയ്യാം. നിങ്ങളുടെ സലൂൺ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Manage salon staff schedules and customer service slots through an online booking tool. Share this with a friend starting a salon shop.',
 cap_mg='Salon-nu slot booking engane set cheyyaam? Staff availability നോക്കി slot ബുക്ക് ചെയ്യാം. Ee video salon thudangaam ennulla koottukaaranu ayachu kodukkoo.')

duo('bkd113', 'consultant', 'B', 'cafe', 'കൺസൾട്ടിംഗ് സമയങ്ങൾ\nഓൺലൈനിൽ ബുക്ക് ചെയ്യാമോ?', [('A', 'wide', 'റോഷാ, കൺസൾട്ടേഷന് വരുന്നവർ സമയം ചോദിച്ചു വിളിക്കുന്നത് ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ആൽവിനേ, നിങ്ങളുടെ ഒഴിവുള്ള സമയം മാത്രം വെബ്സൈറ്റിൽ കാണിക്കാം.'), ('A', 'A', 'ക്ലയന്റിന് വേഗത്തിൽ ബുക്ക് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'ഉവ്വ്, അവർക്ക് സൗകര്യപ്രദമായ സ്ലോട്ട് തിരഞ്ഞെടുക്കാം.'), ('V', 'V', 'ബുക്കിംഗ് പൂർത്തിയായാൽ രണ്ടുപേർക്കും സ്ഥിരീകരണം ലഭിക്കും.'), ('A', 'wide', 'എന്നാൽ എന്റെ കൺസൾട്ടിംഗിന് ഇതാണ് നല്ലത്.')],
 'കൺസൾട്ടിംഗ് എളുപ്പമാക്കൂ\nബുക്കിംഗ് ലിങ്ക് നൽകൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='കൺസൾട്ടന്റുകൾക്ക് സമയം മാനേജ് ചെയ്യാൻ ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വളരെ എളുപ്പമാണ്. വെബ്സൈറ്റ് വഴി ബുക്കിംഗ് എളുപ്പത്തിൽ വാങ്ങാം. നിങ്ങളുടെ ബിസിനസിനും ഇത് വേണോ?',
 cap_en='Consultants can organize their client meetings efficiently with dedicated booking pages. Save time on back-and-forth calls. Want to explore this option?',
 cap_mg='Consulting samayangak online-il book cheyyaamo? Website slot booking vazhi samayam laabhibkaam. Ningalkkum ithu venamo?')
