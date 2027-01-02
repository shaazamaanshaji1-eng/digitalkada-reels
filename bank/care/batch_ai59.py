# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd275', 'new_business', 'B', 'home', 'വെബ്സൈറ്റ് തുടങ്ങും മുൻപ് അറിയാൻ', [('A', 'wide', 'അരുണേ, ബിസിനസിന് വെബ്സൈറ്റ് തുടങ്ങാൻ എന്ത് വേണം?'), ('V', 'V', 'സ്നേഹേ, നല്ലൊരു ഡൊമെയ്ൻ നെയിമും ഹോസ്റ്റിംഗും.'), ('A', 'A', 'വേറെ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ആവശ്യമായ പേജുകളും ലളിതമായ ഡിസൈനും.'), ('V', 'V', 'കസ്റ്റമേഴ്സിന് എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ ആകണം.'), ('A', 'wide', 'ഞാൻ വിവരങ്ങൾ ശേഖരിക്കാം.')],
 'തുടങ്ങും മുൻപ്\nകൃത്യമായി പ്ലാൻ ചെയ്യുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='പുതിയതായി വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട അടിസ്ഥാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Help me plan your new website with the right basics.',
 cap_mg='Help me plan your business site from scratch.')

