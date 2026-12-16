# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd099', 'product_team', 'B', 'cafe', 'ഫിഗ്മ പ്രോട്ടോടൈപ്പ് എന്തിന് വേണം?', [('A', 'wide', 'റോഷാ, കോഡ് എഴുതുന്നതിന് മുൻപ് ഫിഗ്മ പ്രോട്ടോടൈപ്പ് എന്തിന്?'), ('V', 'V', 'ആൽവിനേ, ഡിസൈൻ ടെസ്റ്റ് ചെയ്യാൻ ഇത് വളരെ അത്യാവശ്യമാണ്.'), ('A', 'A', 'ഇതുകൊണ്ട് എന്താണ് പ്രധാനമായും കിട്ടുന്ന നേട്ടം?'), ('V', 'wide', 'കോഡ് മാറ്റുന്നതിനേക്കാൾ ചെലവ് കുറവാണ് ഇത്.'), ('V', 'V', 'ആളുകൾക്ക് ഇത് ക്ലിക്ക് ചെയ്ത് നോക്കാൻ സാധിക്കും.'), ('A', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് ചെയ്യുന്നതാണ് നല്ലത്.')],
 'കോഡിംഗിന് മുൻപ്\nപ്രോട്ടോടൈപ്പ് ചെയ്യൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='കോഡ് എഴുതുന്നതിന് മുൻപ് ഫിഗ്മ പ്രോട്ടോടൈപ്പ് എന്തിനാണ്? ഡിസൈൻ മാറ്റങ്ങൾ എളുപ്പത്തിൽ വരുത്താൻ ഇത് സഹായിക്കും. ഇത് പരീക്ഷിക്കാറുണ്ടോ?',
 cap_en='Why do we need a Figma prototype before writing code? It helps to make design changes easily. Do you try this?',
 cap_mg='Code ezhuthunnatinu munpu Figma prototype enthinaanu? Design maatangal eluppathil varuthaan ithu sahaayikkum.')

duo('uxd101', 'startup_founder', 'A', 'teashop', 'നല്ല ഡിസൈൻ തിരഞ്ഞെടുക്കുന്നതെങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, ശരിയായ ഡിസൈൻ എങ്ങനെ തിരഞ്ഞെടുക്കണം?'), ('V', 'V', 'അനൂ, ഉപയോഗിക്കുന്നവരുടെ ആവശ്യം അറിഞ്ഞ് ചെയ്യണം.'), ('A', 'A', 'അതിൽ പ്രധാനമായും എന്തൊക്കെ നോക്കണം?'), ('V', 'wide', 'ലേഔട്ട് കൃത്യമാണോ എന്ന് പരിശോധിക്കുക.'), ('V', 'V', 'ആളുകൾക്ക് എളുപ്പത്തിൽ കാര്യം നടക്കുമോ എന്ന് നോക്കുക.'), ('A', 'wide', 'ഇത് ബിസിനസിന് വളരെ നല്ലതാണല്ലോ.')],
 'ഉപയോഗം അറിഞ്ഞ്\nഡിസൈൻ ചെയ്യൂ', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ശരിയായ ഡിസൈൻ എങ്ങനെ തിരഞ്ഞെടുക്കണം? ഉപയോക്താക്കളുടെ ആവശ്യം അറിഞ്ഞ് ചെയ്യുക. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ ബാധിക്കുന്നു?',
 cap_en="How to choose the right design? Do it knowing the user's needs. How does this affect your business?",
 cap_mg='Sariyaaya design engane theriekkkanam? Upabhokthakkalude aavashyam arinju cheyyuka.')
