# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act233', 'coach', 'B', 'classroom', '3 കാര്യം: AI content automation', [('A', 'wide', 'ആദർശേ, എഐ വെച്ച് കണ്ടന്റ് ഓട്ടോമേറ്റ് ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ആവശ്യമായ ടൂളുകൾ തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യാൻ സിസ്റ്റം സെറ്റ് ചെയ്യുക.'), ('V', 'V', 'മൂന്നാമതായി, എപ്പോഴും ക്വാളിറ്റി പരിശോധിക്കുക.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമായ വിവരമാണ്.')],
 'മൂന്ന് ഘട്ടങ്ങൾ\nകൃത്യമായ പ്ലാനിംഗ്', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='3 things to know when doing AI content automation for your business.',
 cap_mg='3 things to know when doing AI content automation for your business.')
