# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld108', 'freelancer', 'B', 'office', 'ആറു പേ ചെയ്തു, ആറു പേ ചെയ്തില്ല?', [('A', 'wide', 'രാഹുലേ, ആറു പേ ചെയ്തു, ആറു പേ ചെയ്തില്ല?'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ ഇൻവോയ്സ് ട്രാക്ക് ചെയ്താൽ ഇത് അറിയാം.'), ('A', 'A', 'അത് എങ്ങനെ നോക്കാൻ കഴിയും?'), ('V', 'wide', 'ആര് പണം തന്നു എന്നതിന്റെ കൃത്യമായ റെക്കോർഡ് കിട്ടും.'), ('V', 'V', 'ബാക്കി നിൽക്കുന്ന പേയ്മെന്റുകൾ പെട്ടെന്ന് കാണാം.'), ('A', 'wide', 'ഇനി കണക്കുകൾ സൂക്ഷിക്കാൻ വളരെ എളുപ്പമാണ്.')],
 'ആര് പണം തന്നു?\nകൃത്യമായി ട്രാക്ക് ചെയ്യാം', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ആരെല്ലാം പണം തന്നു, ആരെല്ലാം തരാനുണ്ട് എന്ന് എങ്ങനെ കൃത്യമായി ട്രാക്ക് ചെയ്യാം എന്ന് നോക്കാം.',
 cap_en="Track who paid and who hasn't with online invoices easily.",
 cap_mg='Aaru pay cheythu, aaru cheythilla ennu engane track cheyyam.')

duo('bld111', 'nri_business', 'B', 'gulfoffice', 'ഓൺലൈൻ ബില്ലിംഗ് എന്തിന് ഉപയോഗിക്കണം?', [('A', 'wide', 'ആസിഫേ, ഓൺലൈൻ ബില്ലിംഗ് എന്തിന് ഉപയോഗിക്കണം?'), ('V', 'V', 'ഷഹാനേ, കടലാസ് ബില്ലുകൾ ഒഴിവാക്കി വിവരങ്ങൾ സൂക്ഷിക്കാം.'), ('A', 'A', 'ഇത് എവിടെ ഇരുന്നും നോക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഏത് സ്ഥലത്തുനിന്നും കണക്കുകൾ കാണാം.'), ('V', 'V', 'ഓട്ടോമാറ്റിക് റസീപ്റ്റ് വഴിയുള്ള പേയ്മെന്റും നടക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ പരീക്ഷിച്ചു നോക്കാം.')],
 'ഡിജിറ്റൽ ബില്ലിംഗ്\nസമയം ലാഭിക്കാം', topics.CTAS['bill'][0], theme='new',
 cap_ml='വിദേശത്ത് ഇരുന്ന് നാട്ടിലെ ബിസിനസ്സ് കണക്കുകൾ ഓൺലൈൻ ബില്ലിംഗ് വഴി എളുപ്പത്തിൽ നോക്കാം.',
 cap_en='Manage your business billing online from anywhere in the world.',
 cap_mg='Online billing vazhi business kanakkukal engane nokkam.')

