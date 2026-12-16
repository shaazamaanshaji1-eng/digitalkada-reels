# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd120', 'spices_export', 'B', 'office', 'ഓൺലൈൻ വിൽപനയിൽ ഡെലിവറി എങ്ങനെ ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, സ്പൈസസ് ഓൺലൈൻ ആയി വിക്കുമ്പോൾ ഡെലിവറി എങ്ങനെ സുഗമമാക്കാം?'), ('V', 'V', 'നേഹേ, കൃത്യമായ ഷിപ്പിംഗ് അല്ലെങ്കിൽ ഡെലിവറി പ്ലാൻ ആദ്യമേ ഉണ്ടാക്കണം.'), ('A', 'A', 'സ്റ്റോക്കും ഓർഡറുകളും എങ്ങനെ കൈകാര്യം ചെയ്യണം?'), ('V', 'wide', 'ദിവസവും സ്റ്റോക്കും ഓർഡറുകളും നോക്കാൻ ആളുണ്ടോ എന്ന് ഉറപ്പാക്കുക.'), ('V', 'V', 'റിട്ടേൺ പോളിസി വ്യക്തമായി വെബ്സൈറ്റിൽ എഴുതി വെക്കണം.'), ('A', 'wide', 'എന്നാൽ ഡെലിവറി പാർട്ണറെയും പോളിസിയും ആദ്യം റെഡിയാക്കാം.')],
 'ഡെലിവറി പ്ലാനും പോളിസിയും\nതുടക്കത്തിലേ വ്യക്തമാക്കുക.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലൂടെ ഉൽപ്പന്നങ്ങൾ അയക്കുമ്പോൾ ഡെലിവറി പാർട്ണറും റിട്ടേൺ പോളിസിയും കൃത്യമായിരിക്കണം. ദിവസവും സ്റ്റോക്ക് മാനേജ് ചെയ്യാൻ ആളുണ്ടെന്ന് ഉറപ്പാക്കുക. നിങ്ങളുടെ ഡെലിവറി പ്ലാൻ തയ്യാറാണോ?',
 cap_en='Managing shipping and stock for your online store efficiently. Ensure clear return policies and daily order management. Is your delivery system ready?',
 cap_mg='Online business-il delivery engane manage cheyyaam? Clear delivery plan make cheyyu.')
