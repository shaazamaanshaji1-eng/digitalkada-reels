# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd146', 'nri_business', 'B', 'hotellobby', 'ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ പ്രധാനമോ?', [('A', 'wide', 'ജെയ്സൺ, ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ പ്രധാനമോ?'), ('V', 'V', 'നീതൂ, തീർച്ചയായും, ഓൺലൈൻ മുഖമാണിത്.'), ('A', 'A', 'എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'പേര് വളരെ ലളിതമായിരിക്കണം.'), ('V', 'V', 'ആളുകൾക്ക് ഓർക്കാൻ എളുപ്പമാകണം.'), ('A', 'wide', 'ഞാൻ പുതിയ പേര് നോക്കാം.')],
 'നല്ല ഡൊമെയ്ൻ പേര്\nബിസിനസിന് കരുത്താണ്', topics.CTAS['care'][0], theme='new',
 cap_ml='ബിസിനസ് ഓൺലൈനിലേക്ക് കൊണ്ടുപോകുമ്പോൾ ഡൊമെയ്ൻ തിരഞ്ഞെടുക്കുന്നത് എങ്ങനെ? ആളുകൾക്ക് പെട്ടെന്ന് ഓർക്കാൻ എന്ത് ചെയ്യണം?',
 cap_en='How to choose a domain when taking your business online? What helps people remember it easily?',
 cap_mg='Business online-ilekku kondupokumbol domain theranjedukkunnathu engane? Aalukalukku pettannu orkaan enthu cheyyanam?')
