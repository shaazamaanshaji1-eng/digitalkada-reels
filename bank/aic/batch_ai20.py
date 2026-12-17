# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act090', 'busy_owner', 'B', 'office', '3 കാര്യം: എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ', [('A', 'wide', 'രാഹുലേ, ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ എന്താണ് പ്രധാനം?'), ('V', 'V', 'നേഹേ, മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക.'), ('A', 'A', 'പറഞ്ഞു തരൂ.'), ('V', 'wide', 'ഒന്ന് റൂൾസ്, രണ്ട് പരിശോധന, മൂന്ന് പ്ലാൻ.'), ('V', 'V', 'ഇവ കൃത്യമായാൽ കാര്യങ്ങൾ സുഗമമാകും.'), ('A', 'wide', 'ഞാൻ ഇത് നടപ്പിലാക്കാം.')],
 'ഓട്ടോമേഷൻ എളുപ്പമാക്കാൻ\nഇവ ഓർക്കുക', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three important things to know when doing AI content automation.',
 cap_mg='AI content automation cheyyumbol arinjirikkantha moonu pradhaana karyangal.')

