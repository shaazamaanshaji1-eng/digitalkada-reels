# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld120', 'freelancer', 'A', 'home', 'പണം തന്നത് ആരെന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'അരുണേ, പണം തത് ആരെന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'സ്നേഹേ, ഓൺലൈൻ ബില്ലിംഗ് സിസ്റ്റം നോക്കൂ.'), ('A', 'A', 'റെക്കോർഡ് കിട്ടുമോ?'), ('V', 'wide', 'ആര് തന്നു എന്ന് നോക്കാം.'), ('V', 'V', 'ഓട്ടോമാറ്റിക് റീസിപ്റ്റ് പോകും.'), ('A', 'wide', 'ഇനി കണക്ക് കൂട്ടാൻ എളുപ്പമാണ്.')],
 'പണം തന്നവർ ആരെന്ന്\nകൃത്യമായി അറിയാം', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ആര് പണം തന്നു എന്ന് അറിയാൻ ഓൺലൈൻ ബില്ലിംഗ് സഹായിക്കും. ഓട്ടോമാറ്റിക് റീസിപ്റ്റും കിട്ടും.',
 cap_en='Know who paid instantly with digital billing and automatic receipts. Do you use online billing?',
 cap_mg='Aaru pay cheythu ennu online billing vazhi engane track cheyyanam ennarinjo?')
