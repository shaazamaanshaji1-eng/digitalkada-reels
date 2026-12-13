# soft: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swt025', 'manufacturer', 'B', 'office', '3 കാര്യം: സോഫ്റ്റ് വെയർ വാങ്ങാൻ മുൻപ്', [('A', 'wide', 'രാഹുലേ, 1. പ്രോസസ് എഴുതി വെക്കുക.\n2. ആവശ്യമായ റിപ്പോർട്ടുകൾ തിരിച്ചറിയുക.\n3. ടൂണൽ ഫ്ലോ ചോദിക്കുക.'), ('V', 'V', 'നേഹേ, ഇത് എന്തിനാണ്?'), ('A', 'A', 'സോഫ്റ്റ് വെയർ നിങ്ങളുടെ ബിസിനസിനായി മാത്രം പ്രവർത്തിക്കണം.'), ('V', 'wide', 'ഇത് ചെയ്താൽ തീരുമാനം ക്ലിയർ.')],
 '3 കാര്യം പരിശോധിക്കൂ.\nതീരുമാനം ക്ലിയർ.', topics.CTAS['soft'][0], theme='tip',
 cap_ml='സോഫ്റ്റ് വെയർ വാങ്ങാൻ മുൻപ് 3 കാര്യം പരിശോധിക്കുക. ബിസിനസ് ഓണറുകൾക്ക് പ്രധാനം. നിങ്ങളുടെ ബിസിനസിലും ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Check 3 things before buying software. Essential for business owners. Are you doing this in your business too?',
 cap_mg='Software vannu mupp 3 karyam parishodhikkuka. Business owners ku pradhanam. Neeya business ilum ee cheyyo undo?')

