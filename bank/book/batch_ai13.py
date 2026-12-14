# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd063', 'consultant', 'B', 'home', 'നോ-ഷോ കുറയ്ക്കാൻ\nറിമൈൻഡർ നൽകിയാൽ മതിയോ?', [('A', 'wide', 'അരുണേ, ബുക്ക് ചെയ്തിട്ട് വരാത്തത് കാരണം ഒരുപാട് സമയം നഷ്ടപ്പെടുന്നു.'), ('V', 'V', 'സ്നേഹേ, ബുക്കിംഗ് സമയത്തിന് മുൻപ് ഓട്ടോമാറ്റിക് റിമൈൻഡർ അയച്ചു നോക്കൂ.'), ('A', 'A', 'ഇതിലൂടെ അവർക്ക് അപ്പോയിന്റ്മെന്റ് കാര്യം കൃത്യമായി ഓർമ്മ വരും.'), ('V', 'wide', 'ക്യാൻസലേഷൻ നിയമങ്ങൾ മുൻകൂട്ടി അറിയിക്കുന്നതും നന്നായിരിക്കും.')],
 'റിമൈൻഡറുകൾ വഴി സമയം\nനഷ്ടപ്പെടുന്നത് ഒഴിവാക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ബിസിനസ്സിൽ നോ-ഷോ കുറയ്ക്കാൻ റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. അപ്പോയിന്റ്മെന്റ് കൃത്യമായി നടക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം? കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Reduce no-shows in your business with automated reminders. What are the key things to notice for successful appointments? Comment to know more.',
 cap_mg='Business-il no-show kuraykkaan reminder system sahayikkum. Appointment krithyamayi nadakkan enthoke dhardhikkanam? Kooduthal ariyan comment cheyyu.')

duo('bkd064', 'tuition', 'A', 'classroom', 'ട്യൂഷൻ സെന്ററുകളിൽ സ്ലോട്ട്\nബുക്കിംഗ് ആവശ്യമാണോ?', [('A', 'wide', 'ആദർശേ, ഓരോ ബാച്ചിലും എത്ര കുട്ടികൾ ഉണ്ടെന്ന് അറിയാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നിമ്മീ, ഒരു ബാച്ചിൽ എത്ര സീറ്റ് വേണമെന്ന് മുൻകൂട്ടി നിശ്ചയിക്കാൻ പറ്റും.'), ('A', 'A', 'സീറ്റുകൾ തീരുന്ന മുറയ്ക്ക് ബുക്കിംഗ് തനിയെ ക്ലോസ് ആകുമോ?'), ('V', 'wide', 'അതെ, നിശ്ചിത എണ്ണം കഴിഞ്ഞാൽ സ്ലോട്ടുകൾ സിസ്റ്റം മാറ്റും.')],
 'ബാച്ചുകൾ കൃത്യമായി\nമാനേജ് ചെയ്യാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിൽ ബാച്ച് മാനേജ്\u200cമെന്റ് എളുപ്പമാക്കാൻ സ്ലോട്ട് ബുക്കിംഗ് സഹായിക്കും. ഓരോ ബാച്ചിലെയും സീറ്റുകൾ മുൻകൂട്ടി തീരുമാനിക്കാം. നിങ്ങളുടെ ട്യൂഷൻ സെന്ററിൽ ഇത് പരീക്ഷിക്കണോ?',
 cap_en='Slot booking helps manage batches easily in tuition centers. Fix the number of seats per batch in advance. Want to try this for your tuition center?',
 cap_mg='Tuition center-ukalil batch management eluppamakkan slot booking sahayikkum. Oro batch-ileyum seats munkootti theerumanikkam. Ningalude tuition center-il ithu pareekshikkano?')
