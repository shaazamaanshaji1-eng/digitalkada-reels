# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd104', 'clinic', 'A', 'office', 'Instagram automation നിയമപരമായോ?', [('A', 'wide', 'രാഹുലേ, ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നത് നിയമപരമാണോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, ഔദ്യോഗിക API ഉപയോഗിച്ചാൽ.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം?'), ('V', 'wide', 'നിയമങ്ങൾ പാലിച്ച് ടൈം ലാഭിക്കാം.'), ('V', 'V', 'ഫേക്ക് ബോട്ടുകൾ അക്കൗണ്ടിന് പണിയാകും.'), ('A', 'wide', 'വളരെ ഉപകാരപ്രദമായ വിവരം.')],
 'നിയമങ്ങൾ പാലിച്ച്\nമുന്നോട്ട് പോവുക.', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷൻ നിയമപരമാണോ എന്ന് പലർക്കും സംശയമുണ്ട്. ഔദ്യോഗിക API ഉപയോഗിച്ചാൽ പ്രശ്നമില്ല. നിങ്ങളുടെ പേജിൽ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Many wonder if Instagram automation is legal. It is fine with official APIs. Have you tried this on your page?',
 cap_mg='Instagram automation legal aano ennu palarkkum samshayam und. Official API upayogichal preshnamilla. Ningalude page-il ithu parikshichittundo?')

duo('igd108', 'service_business', 'A', 'gulfoffice', 'കട തുടങ്ങുന്ന സുഹൃത്തിന് ഈ കാര്യം പറയൂ', [('A', 'wide', 'ആസിഫേ, കട തുടങ്ങുന്ന എന്റെ സുഹൃത്തിന് ഒരു സംശയം.'), ('V', 'V', 'ഷഹാനേ, ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷനെക്കുറിച്ചാണോ?'), ('A', 'A', 'അതെ, അത് എങ്ങനെ ചെയ്യണം എന്ന് അറിയണം.'), ('V', 'wide', 'ഔദ്യോഗിക മാർഗ്ഗങ്ങൾ മാത്രം ഉപയോഗിക്കാൻ പറയൂ.'), ('V', 'V', 'അക്കൗണ്ട് സേഫ് ആയിരിക്കും.'), ('A', 'wide', 'ഞാൻ അവന് ഈ വിവരം അയച്ചു കൊടുക്കാം.')],
 'ഈ വിവരം കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='പുതിയതായി കട തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷനെക്കുറിച്ച് ഇത് പറഞ്ഞു കൊടുക്കൂ. ഈ വീഡിയോ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tell this about Instagram automation to friends starting a new shop. Send this video to that friend.',
 cap_mg='Puthiyതായി kada thudangunna koottukarkku Instagram automation-nekkurichu ithu paranju kodukoo. Ee video aa suhruthinu ayachu kodukoo.')

