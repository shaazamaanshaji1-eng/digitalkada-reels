# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld070', 'service_business', 'B', 'office', 'ആര് പണം തന്നു എന്ന് എങ്ങനെ അറിയും?', [('A', 'wide', 'രാഹുലേ, പണം തന്നതും തരാത്തതും എങ്ങനെ ട്രാക്ക് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ പേയ്മെന്റ് സിസ്റ്റം വഴി ഇത് എളുപ്പത്തിൽ അറിയാം.'), ('A', 'A', 'ഓട്ടോമാറ്റിക് റസീപ്റ്റ് കിട്ടുമോ?'), ('V', 'wide', 'അതെ, പണം ലഭിച്ച ഉടൻ കസ്റ്റമർക്ക് റസീപ്റ്റ് പോകും.'), ('V', 'V', 'ആര് പേ ചെയ്തു എന്ന് ലിസ്റ്റിൽ കൃത്യമായി കാണിക്കുകയും ചെയ്യും.'), ('A', 'wide', 'ഇനി കണക്കുകൾ തെറ്റാൻ സാധ്യതയില്ല.')],
 'കൃത്യമായ ട്രാക്കിംഗ്\nവ്യാപാരികൾക്ക് ആവശ്യം', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ആര് പണം തന്നു, ആര് തന്നില്ല എന്ന് കൃത്യമായി ട്രാക്ക് ചെയ്യാൻ ഡിജിറ്റൽ സംവിധാനങ്ങൾ സഹായിക്കും. ഇത് നിങ്ങളുടെ ബിസിനസ്സ് കൂടുതൽ സുഗമമാക്കും.',
 cap_en="Track who has paid and who hasn't with digital payment systems. This keeps your business accounts clean and simple.",
 cap_mg='Aaru panam thannu, aaru thannilla ennu kruthyamayi track cheyyan digital samvidhangal sahajikkum. Ithu ningalude business kooduthal sugamamakkum.')
