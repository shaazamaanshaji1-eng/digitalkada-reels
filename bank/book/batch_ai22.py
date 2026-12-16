# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd099', 'salon', 'A', 'shop', 'സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് ആളുകൾ\nവരാത്തത് എങ്ങനെ ഒഴിവാക്കാം?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് പലരും വരാറില്ല, ഇത് വലിയ നഷ്ടമാണ്.'), ('V', 'V', 'ബിനൂ, അതിനാണ് നോ-ഷോ കുറയ്ക്കാൻ റിമൈൻഡർ സിസ്റ്റം ഉപയോഗിക്കുന്നത്.'), ('A', 'A', 'അത് എങ്ങനെയാണ് അവരെ ഓർമ്മിപ്പിക്കുന്നത്?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്തിന് മുൻപേ കസ്റ്റമർക്ക് ഓട്ടോമാറ്റിക് മെസ്സേജ് പോകും.'), ('V', 'V', 'ക്യാൻസലേഷൻ റൂൾസും അഡ്വാൻസ് പേയ്മെന്റും വേണമെങ്കിൽ ഇതിൽ സെറ്റ് ചെയ്യാം.'), ('A', 'wide', 'അപ്പോൾ വരാത്തവരുടെ എണ്ണം കുറയുമല്ലോ, ഇത് നല്ലതാണ്.')],
 'നോ-ഷോ കുറയ്ക്കാൻ\nറിമൈൻഡർ സെറ്റ് ചെയ്യാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ ബിസിനസ്സിൽ ബുക്കിംഗ് കഴിഞ്ഞ് ആളുകൾ വരാതിരിക്കുന്നത് ഒഴിവാക്കാൻ റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. ഓട്ടോമാറ്റിക് മെസ്സേജുകൾ കസ്റ്റമറെ കൃത്യസമയത്ത് എത്തിക്കും. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Reduce no-shows in your salon with automated reminders. Send timely messages to customers and ensure your slots are filled. Want to know more about booking systems?',
 cap_mg='Salon-il booking kazhinju alukal varathathu thadayan reminder sahayikkum. Automatic message vazhi no-show kurakkam. Kooduthal ariyan message cheyyu.')

duo('bkd100', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ സെന്ററിലെ ബാച്ചുകൾ\nഓൺലൈനായി സെറ്റ് ചെയ്യാമോ?', [('A', 'wide', 'ആദർശേ, ട്യൂഷൻ സെന്ററിൽ ഓരോ ബാച്ചിനും സ്ലോട്ട് ബുക്കിംഗ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും, ഓരോ ബാച്ചിലെയും സീറ്റുകൾ അനുസരിച്ച് സ്ലോട്ടുകൾ നൽകാം.'), ('A', 'A', 'കുട്ടികൾക്ക് സ്വയം ബാച്ച് തിരഞ്ഞെടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, അവൈലബിൾ ആയ ബാച്ചുകൾ അവർക്ക് വെബ്സൈറ്റിൽ കാണാൻ സാധിക്കും.'), ('V', 'V', 'ഓരോ ബാച്ചിലെയും കുട്ടികളുടെ എണ്ണം കൃത്യമായി മാനേജ് ചെയ്യാൻ ഇതിലൂടെ പറ്റും.'), ('A', 'wide', 'എന്നാൽ ഇത് ബാച്ച് തിരിക്കാനുള്ള ബുദ്ധിമുട്ട് ഒഴിവാക്കുമല്ലോ.')],
 'ബാച്ചുകൾ ഇനി കൃത്യമായി\nഓൺലൈനായി ക്രമീകരിക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിൽ ബാച്ച് വൈസ് സ്ലോട്ട് ബുക്കിംഗ് നൽകുന്നത് അഡ്മിഷൻ എളുപ്പമാക്കും. കുട്ടികൾക്ക് ലഭ്യമായ ബാച്ചുകൾ തിരഞ്ഞെടുക്കാൻ സൗകര്യമുണ്ടാകും. നിങ്ങളുടെ ട്യൂഷൻ സെന്ററിന് ഇത് വേണോ?',
 cap_en='Organize tuition batches easily with online slot booking. Manage student strength in each batch without manual errors. Is your tuition center ready for automation?',
 cap_mg='Tuition center-il batch wise slot booking set cheyyam. Alukalude ennam anusarichu batch thirikkan ithu sahayikkum. Ningalku ithu avashyamano?')
