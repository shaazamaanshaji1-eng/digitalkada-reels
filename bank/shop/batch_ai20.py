# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd093', 'nri_seller', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് ഓൺലൈൻ ബിസിനസ് നോക്കും?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പ് നോക്കണം.'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ ഡാഷ്ബോർഡ് വഴി ഓർഡറുകൾ നോക്കാം.'), ('A', 'A', 'ഡെലിവറി സ്റ്റാറ്റസ് ട്രാക്ക് ചെയ്യാമോ?'), ('V', 'wide', 'ഷിപ്പിംഗ് പാർട്ണർ അപ്പ്ഡേറ്റുകൾ നൽകും.'), ('V', 'V', 'റീട്ടേൺ പോളിസി ക്ലിയർ ആയിരിക്കണം.'), ('A', 'wide', 'കലാകരിയിൽ നിന്ന് എല്ലാം മാനേജ് ചെയ്യാം.')],
 'ദൂരം അല്ലെങ്കിൽ പ്രശ്നം\nഡാറ്റ ഉപയോഗിക്കൂ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് നോക്കാൻ ഓൺലൈൻ ഡാഷ്ബോർഡ് സഹായിക്കും. ഡെലിവറി സ്റ്റാറ്റസ് ട്രാക്ക് ചെയ്യാൻ സൗകര്യമാണ്. ഈ വീഡിയോ ഗൾഫിലിരിക്കുന്ന സഹോദരന് അയയ്ക്കൂ.',
 cap_en='Online dashboard helps manage business from Gulf. Delivery status tracking is easy. Send this video to your brother in Gulf.',
 cap_mg='Gulfil irunna business nokkan online dashboard sahayikkum. Delivery status tracking easy. Ee video Gulfil irunna saphadan ayyukku.')

duo('spd094', 'handmade_seller', 'A', 'cafe', 'ഹാൻഡ്മെയ്ഡ് സെയിലർക്ക് പുതിയ മാർഗ്ഗം', [('A', 'wide', 'റോഷാ, ഹാൻഡ്മെയ്ഡ് ഉത്പന്നങ്ങൾ ഓൺലൈൻ വിൽക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, സ്റ്റോക്ക് കൗണ്ടുകൾ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'ഓർഡർ നോട്ടിഫിക്കേഷൻ എങ്ങനെ കിട്ടും?'), ('V', 'wide', 'സൈറ്റ് അറസ്റ്റ് വെബ്ഹുക്ക് വഴി അറിയിക്കും.'), ('V', 'V', 'ഇത് മിസ്റ്റേക്ക് ഒഴിവാക്കും, കൂടുതൽ സമയം ലഭിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്തോ.')],
 'സ്റ്റോക്ക് കൂട്ടിയോ\nമുന്നോട്ട് പോകൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഹാൻഡ്മെയ്ഡ് സെയിലർമാർക്ക് ഓൺലൈൻ ഷോപ്പ് പ്രധാനമാണ്. സ്റ്റോക്ക് അപ്ഡേറ്റും നോട്ടിഫിക്കേഷനും സമയം ലാഭിക്കും. നിങ്ങളുടെ സ്റ്റോക്ക് മാനേജ്മെന്റ് കളിക്കുന്നുണ്ടോ?',
 cap_en='Online shop is important for handmade sellers. Stock updates and notifications save time. Are you managing your stock?',
 cap_mg='Handmade sellers online shop pradhanam. Stock updates an notifications time lahhikkum. Neengalku stock management karikkundo?')
