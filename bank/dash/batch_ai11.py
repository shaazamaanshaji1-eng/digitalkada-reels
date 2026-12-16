# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd059', 'multi_branch', 'A', 'office', 'എല്ലാ ബ്രാഞ്ചിന്റെയും കണക്ക്\nഒരു സ്ക്രീനിൽ കാണാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പല സ്ഥലത്തുള്ള ബ്രാഞ്ചുകളുടെ കണക്ക് ഒരുമിച്ച് കാണാൻ എന്താണ് വഴി?'), ('V', 'V', 'നേഹേ, എല്ലാ ബ്രാഞ്ചുകളിലെയും വിവരങ്ങൾ ഒരു ഡാഷ്ബോർഡിലേക്ക് കണക്ട് ചെയ്താൽ മതി.'), ('A', 'A', 'അപ്പോൾ ഓരോ മാനേജരെയും വിളിച്ച് ഡാറ്റ ചോദിക്കേണ്ടി വരില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഓരോ ബ്രാഞ്ചിലെയും സെയിൽസും സ്റ്റോക്കും തത്സമയം ഒരു സ്ക്രീനിൽ തെളിയും.'), ('V', 'V', 'ഏത് ബ്രാഞ്ചിലാണ് കൂടുതൽ ലാഭം ഉണ്ടാകുന്നതെന്ന് ഇതിലൂടെ പെട്ടെന്ന് മനസ്സിലാക്കാം.'), ('A', 'wide', 'ഇത് ബിസിനസ് തീരുമാനങ്ങൾ എടുക്കാൻ വലിയ സഹായമാകും.')],
 'എല്ലാ ബ്രാഞ്ചും\nഒരൊറ്റ സ്ക്രീനിൽ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='ഒന്നിലധികം ബ്രാഞ്ചുകൾ ഉള്ളവർക്ക് ഓരോ സ്ഥലത്തെയും കണക്കുകൾ ഒരുമിച്ച് കാണാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. മാനേജർമാരെ വിളിച്ചു ചോദിക്കാതെ തന്നെ കാര്യങ്ങൾ അറിയാം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='View all branch data on a single screen with a business dashboard. Track sales and stock across locations in real-time. Do you have multiple branches?',
 cap_mg='Ella branch-inteyum kanakkukal oru screen-il kaanan dashboard sahayikkum. Real-time aayi stock-um sales-um manassilaakkaam. Ithu upayogapradhamano?')
