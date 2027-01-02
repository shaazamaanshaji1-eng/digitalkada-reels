# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd278', 'agency', 'A', 'gulfoffice', 'എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ചെയ്യാൻ എന്ത്?', [('A', 'wide', 'ആസിഫേ, കണ്ടന്റ് ഓട്ടോമേഷൻ ചെയ്യാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ഷഹാനേ, നല്ലൊരു എഐ സിസ്റ്റം സജ്ജമാക്കണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?'), ('V', 'wide', 'പോസ്റ്റുകൾ തയ്യാറാക്കി ഷെഡ്യൂൾ ചെയ്യാം.'), ('V', 'V', 'മനുഷ്യൻ്റെ മേൽനോട്ടം എപ്പോഴും വേണം.'), ('A', 'wide', 'ഞാൻ ഈ സിസ്റ്റം മനസ്സിലാക്കാം.')],
 'എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ\nഎങ്ങനെ ചെയ്യാം?', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ ഉപയോഗിച്ച് കണ്ടന്റ് ഓട്ടോമേറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം എന്ന് നോക്കാം. കൃത്യമായ പ്ലാനിംഗ് ആവശ്യമാണ്. ഈ വിവരം സഹായകരമായോ?',
 cap_en='How to set up AI content automation for your business page. Proper planning makes it effective. Was this helpful?',
 cap_mg='AI content automation engane cheyyuka? Correct planning venam. Inni ithu try cheyyumo?')

duo('acd280', 'shop_owner', 'A', 'teashop', 'എഐ എഴുതുന്ന വിവരങ്ങൾ വിശ്വസിക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, എഐ എഴുതുന്ന എല്ലാ വിവരങ്ങളും ശരിയാണോ?'), ('V', 'V', 'അനൂ, അത് പൂർണ്ണമായി വിശ്വസിക്കാൻ ആകില്ല.'), ('A', 'A', 'പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'നമ്മൾ തന്നെ വിവരങ്ങൾ പരിശോധിക്കണം.'), ('V', 'V', 'തെറ്റുകൾ തിരുത്തിയ ശേഷം ഉപയോഗിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇനി ഇത് പരിശോധിക്കാം.')],
 'എഐ വിവരങ്ങൾ എപ്പോഴും\nപരിശോധിക്കുക.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ എഴുതുന്ന വിവരങ്ങൾ പൂർണ്ണമായി വിശ്വസിക്കാമോ? കൃത്യത ഉറപ്പാക്കാൻ മനുഷ്യൻ്റെ പരിശോധന ആവശ്യമാണ്. ഈ കാര്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Can you fully trust information written by AI? Human check is necessary to ensure accuracy. Do you check your posts?',
 cap_mg='AI ezhuthunna vivarangal viswasikkamo? Correctness urappakkan human check venam. Ningal ithu sradhikkaraundo?')
