# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act237', 'agency', 'A', 'gulfoffice', '3 കാര്യം: AI content system', [('A', 'wide', 'ആസിഫേ, എഐ കണ്ടന്റ് സിസ്റ്റം എങ്ങനെ പ്ലാൻ ചെയ്യാം?'), ('V', 'V', 'ഷഹാനേ, ആദ്യം ടോപ്പിക് ലിസ്റ്റ് തയ്യാറാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'കൃത്യമായ പ്രോംപ്റ്റുകളും റൂൾസും സെറ്റ് ചെയ്യുക.'), ('V', 'V', 'മൂന്നാമത്, ഓട്ടോമാറ്റിക് ഷെഡ്യൂളിംഗ് വെക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ മതിയാകുമല്ലോ.')],
 'മൂന്ന് കാര്യങ്ങൾ\nകൃത്യമായി ചെയ്യുക', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ കണ്ടന്റ് സിസ്റ്റം ഉണ്ടാക്കാൻ ഈ 3 കാര്യങ്ങൾ നോക്കുക. ഇത് ഉപകാരപ്പെട്ടോ?',
 cap_en='Check these 3 things to make an AI content system. Was this helpful?',
 cap_mg='AI content system undakkan ee 3 karyangal nokkuka. Ithu upakarappetto?')
