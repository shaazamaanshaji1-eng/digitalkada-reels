# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd109', 'trader', 'A', 'shop', 'ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ വാങ്ങുമ്പോൾ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിലേക്ക് ഒരു പുതിയ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ എടുക്കാൻ നോക്കുകയാണ്.'), ('V', 'V', 'ബിനൂ, റെഡിമെയ്ഡ് ടൂളുകൾ ഒരുപാട് ഉണ്ടല്ലോ, പക്ഷെ നിങ്ങളുടെ രീതിക്ക് അത് ചേരുമോ എന്ന് നോക്കണം.'), ('A', 'A', 'അതെങ്ങനെയാണ് മുൻകൂട്ടി മനസ്സിലാക്കുക?'), ('V', 'wide', 'സ്റ്റോക്ക് എടുക്കുന്നതും ബില്ല് ചെയ്യുന്നതും നിലവിൽ എങ്ങനെയാണെന്ന് ആദ്യം എഴുതി വെക്കുക.'), ('V', 'V', 'നിങ്ങളുടെ ആ പ്രോസസ് അതേപടി ചെയ്യാൻ പറ്റുന്ന ടൂൾ വേണം തിരഞ്ഞെടുക്കാൻ.'), ('A', 'wide', 'ശരിയാണ്, ബിസിനസ് രീതി സോഫ്റ്റ്\u200cവെയറിന് വേണ്ടി മാറ്റാൻ പറ്റില്ലല്ലോ.')],
 'ബിസിനസ് പ്രോസസ്\nആദ്യം എഴുതൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിന് അനുയോജ്യമായ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ തിരഞ്ഞെടുക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. നിലവിലെ രീതികൾ എഴുതി വെക്കുന്നത് ഗുണം ചെയ്യും. കൂടുതൽ അറിയണോ?',
 cap_en='Choosing the right billing software for your shop depends on your current business process. Write down your workflow first. Want to learn more?',
 cap_mg='Ningalude shoppinu cherunna billing software engine thiranjedukkam? Business process adyam ezhuthi vekkuka. Kooduthal ariyan software ennu comment cheyyu.')

duo('swd110', 'manufacturer', 'B', 'office', 'നിങ്ങളുടെ ബിസിനസ് പ്രോസസ്\nഎഴുതി വെച്ചിട്ടുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഫാക്ടറിയിലെ കാര്യങ്ങൾ മാനേജ് ചെയ്യാൻ ഒരു സോഫ്റ്റ്\u200cവെയർ വേണം.'), ('V', 'V', 'നേഹേ, അതിനായി ആദ്യം ഓരോ സ്റ്റെപ്പും ആരെല്ലാം ചെയ്യുന്നു എന്ന് കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'അത് ഡെവലപ്പർ ചെയ്തു തരില്ലേ?'), ('V', 'wide', 'ഇല്ല, നിങ്ങളുടെ ബിസിനസ് എങ്ങനെ നടക്കുന്നു എന്ന് നിങ്ങളാണ് പറഞ്ഞു കൊടുക്കേണ്ടത്.'), ('V', 'V', 'ഓർഡർ വരുന്നത് മുതൽ ഡെലിവറി വരെ ഓരോ ഘട്ടവും പേപ്പറിൽ എഴുതുന്നത് പണി എളുപ്പമാക്കും.'), ('A', 'wide', 'എന്നാൽ ഉടനെ തന്നെ ആ പ്രോസസ് ഒന്ന് നോട്ട് ചെയ്യാം.')],
 'പ്രോസസ് പ്ലാൻ\nആദ്യം ചെയ്യൂ', topics.CTAS['soft'][0], theme='new',
 cap_ml='ഫാക്ടറി അല്ലെങ്കിൽ മാനുഫാക്ചറിംഗ് ബിസിനസ്സിൽ സോഫ്റ്റ്\u200cവെയർ ചെയ്യുന്നതിന് മുൻപ് നിങ്ങളുടെ വർക്ക് ഫ്ലോ കൃത്യമായി പ്ലാൻ ചെയ്യണം. ഇത് പണം ലാഭിക്കാൻ സഹായിക്കും.',
 cap_en='Plan your manufacturing workflow before building a software. Documenting each step helps developers build exactly what you need.',
 cap_mg='Software cheyyunnathinu munpu business process ezhuthi vekkunnathinte karyam ariyo? Ithenthukondu mukhyamanu ennu ee video parayunnu.')

duo('swd114', 'trader', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്\nനോക്കി നടത്താമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ഷോപ്പിലെ സ്റ്റോക്കും സെയിൽസും ഇവിടെ ഇരുന്ന് അറിയാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, ഒരു ക്ലൗഡ് ബേസ്ഡ് സോഫ്റ്റ്\u200cവെയർ ഉണ്ടെങ്കിൽ എളുപ്പമാണ്.'), ('A', 'A', 'ഫോണിൽ തന്നെ എല്ലാം കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ഇന്റർനെറ്റ് ഉണ്ടെങ്കിൽ ലോകത്ത് എവിടെ ഇരുന്നും റിപ്പോർട്ടുകൾ നോക്കാം.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും ലാഭവും സ്റ്റോക്കും അപ്പപ്പോൾ തന്നെ അപ്ഡേറ്റ് ആകും.'), ('A', 'wide', 'ഇത് പ്രവാസികൾക്ക് വലിയ ഉപകാരമായിരിക്കും.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് കാര്യങ്ങൾ നിയന്ത്രിക്കാൻ ലേറ്റസ്റ്റ് സോഫ്റ്റ്\u200cവെയർ സംവിധാനങ്ങൾ സഹായിക്കും. പ്രവാസികളായ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Manage your Kerala business from Gulf using cloud-based software. Real-time updates on stock and sales. Send this to your friend in Gulf.',
 cap_mg='Gulfilirunnu nattile business control cheyyan cloud software sahayikkum. Ee video ningalude pravasiyaya suhruthinu ayachu kodukku.')

