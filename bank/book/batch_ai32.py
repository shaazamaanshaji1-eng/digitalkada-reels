# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd138', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേ ബുക്കിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ജെയ്സൺ, എന്റെ ഹോംസ്റ്റേയ്ക്ക് ഒരു ബുക്കിംഗ് വെബ്സൈറ്റ് വേണം, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, നിങ്ങളുടെ ഇന്നത്തെ ബുക്കിംഗ് രീതി എങ്ങനെയാണെന്ന് ആദ്യം നോക്കണം.'), ('A', 'A', 'അത് വെബ്സൈറ്റിന്റെ പ്ലാനിംഗിനെ ബാധിക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും. നിങ്ങൾ അഡ്വാൻസ് എടുക്കുന്നുണ്ടോ, ക്യാൻസലേഷൻ റൂൾസ് എന്തൊക്കെയാണ്?'), ('V', 'V', 'ഇക്കാര്യങ്ങൾ അനുസരിച്ചാണ് സിസ്റ്റം എങ്ങനെ വേണമെന്ന് തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായി പ്ലാൻ ചെയ്തിട്ട് തുടങ്ങാം.')],
 'സിസ്റ്റം ചെയ്യുന്നതിന് മുൻപ്\nകൃത്യമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഹോംസ്റ്റേകൾക്ക് ഒരു ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം ഒരുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ ബിസിനസ് രീതികൾക്കനുസരിച്ച് ഇത് മാറ്റം വരും. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Things to consider when setting up an online booking system for homestays. Features vary based on your business model. Comment for info.',
 cap_mg='Homestay-kalkku online booking system orukkumpol shradhikenda karyangal. Ningalude business reethikalkku anusarichu ithu marum. Kooduthal vivarangalkku comment cheyu.')

duo('bkd139', 'consultant', 'B', 'gulfoffice', 'കൺസൾട്ടിംഗ് ബിസിനസിന് ബുക്കിംഗ്\nഓട്ടോമാറ്റിക് ആക്കാം', [('A', 'wide', 'ആസിഫേ, ഓരോരുത്തരെയും വിളിച്ച് സമയം പറയുന്നതാണ് കൺസൾട്ടിംഗിലെ വലിയ പണി.'), ('V', 'V', 'ഷഹാനേ, അതിന് പകരം കസ്റ്റമറിന് നേരിട്ട് സ്ലോട്ട് സെലക്ട് ചെയ്യാൻ ലിങ്ക് കൊടുക്കാം.'), ('A', 'A', 'നമ്മുടെ ഒഴിവ് അവർക്ക് എങ്ങനെ അറിയാൻ പറ്റും?'), ('V', 'wide', 'നിങ്ങളുടെ കലണ്ടർ ഇതിൽ കണക്ട് ചെയ്യാം, ഒഴിവുള്ള സമയം മാത്രം അവർക്ക് കാണാം.'), ('V', 'V', 'ഓരോ മീറ്റിംഗിനും എത്ര സമയം വേണമെന്ന് നിങ്ങൾക്ക് സെറ്റ് ചെയ്യാവുന്നതാണ്.'), ('A', 'wide', 'ഇനി മുതൽ ബുക്കിംഗ് സിസ്റ്റം വഴി നോക്കാം.')],
 'സമയം ലാഭിക്കാൻ\nസ്ലോട്ട് ബുക്കിംഗ്', topics.CTAS['book'][0], theme='crm',
 cap_ml='കൺസൾട്ടിംഗ് ബിസിനസുകൾക്ക് സമയം ലാഭിക്കാൻ ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് സഹായിക്കും. നിങ്ങളുടെ കലണ്ടർ അനുസരിച്ച് അപ്പോയിന്റ്മെന്റുകൾ ക്രമീകരിക്കാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Online slot booking helps consulting businesses save time. Organize appointments according to your calendar. DM to know more.',
 cap_mg='Consulting business-ukalkku samayam labhikkan online slot booking sahayikkum. Ningalude calendar anusarichu appointments kramageerikkam. Kooduthal ariyan message cheyu.')

duo('bkd140', 'salon', 'A', 'shop', 'പുതിയ സലൂൺ തുടങ്ങുന്നവർക്ക്\nഇതൊരു ഉപകാരമാകും', [('A', 'wide', 'സുരേഷേ, പുതിയ സലൂൺ തുടങ്ങുമ്പോൾ ഫോണിൽ ബുക്കിംഗ് എടുക്കുന്നത് ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ബിനൂ, തുടക്കത്തിൽ കുഴപ്പമില്ല, പക്ഷേ തിരക്ക് കൂടുമ്പോൾ ഓൺലൈൻ സിസ്റ്റം വേണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം?'), ('V', 'wide', 'ഓരോ സ്റ്റാഫിനും എത്ര ബുക്കിംഗ് ഉണ്ടെന്ന് ഒരിടത്ത് തന്നെ കാണാൻ പറ്റും.'), ('V', 'V', 'കസ്റ്റമറിന് കാത്തിരിക്കാതെ സർവീസ് കിട്ടുമെന്ന് ഉറപ്പാക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'ഈ വിവരം സലൂൺ തുടങ്ങുന്ന എന്റെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='പുതിയ സലൂൺ തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഒരു ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം വലിയ സഹായമാകും. സ്റ്റാഫിന്റെ ജോലി എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='An online booking system is a great help for those starting a new salon. It makes staff management easier. Send this video to your friend.',
 cap_mg='Puthiya salon thudangan agrahikkunnavarkku online booking system valiya sahayamakum. Staff-inte joli eluppamakkan ithu sahayikkum. Ee video ningalude suhruthinu ayachu kodukku.')

