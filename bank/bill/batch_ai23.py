# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld106', 'nri_business', 'B', 'gulfoffice', 'ആര് പണം തന്നു എന്ന് അറിയാൻ വഴി?', [('A', 'wide', 'ആസിഫേ, ആര് പണം തന്നു എന്ന് അറിയാൻ വഴി?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ പേയ്മെന്റ് ഹിസ്റ്ററി പരിശോധിക്കാം.'), ('A', 'A', 'കൃത്യമായ വിവരം കിട്ടുമോ?'), ('V', 'wide', 'ഓട്ടോമാറ്റിക് അപ്ഡേറ്റുകൾ വഴി അറിയാൻ സാധിക്കും.'), ('V', 'V', 'കാലതാമസം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്പെടും.')],
 'പേയ്മെന്റ് വിവരങ്ങൾ\nകൃത്യമായി അറിയാം', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ആര് പണം തന്നു എന്ന് എങ്ങനെ അറിയാം? പേയ്മെന്റ് വിവരങ്ങൾ ട്രാക്ക് ചെയ്യാൻ ഈ വഴി നോക്കൂ.',
 cap_en='How to know who paid? Check out this way to track payment records easily.',
 cap_mg='Aaru panam thannu ennu engane ariyam? Payment details track cheyyu.')
