# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd274', 'busy_owner', 'B', 'cafe', 'AI വഴി കണ്ടന്റ് ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'റോഷാ, കണ്ടന്റ് വർക്ക് ഒക്കെ എഐക്ക് വിടാമോ?'), ('V', 'V', 'ആൽവിനേ, ഡ്രാഫ്റ്റും ഐഡിയയും എഐ എടുത്തു തരും.'), ('A', 'A', 'അപ്പൊ പിന്നെ നമ്മൾ ഒന്നും ചെയ്യേണ്ടേ?'), ('V', 'wide', 'അല്ല, ഫൈനൽ ചെക്ക് നമ്മൾ തന്നെ ചെയ്യണം.'), ('V', 'V', 'തെറ്റായ കാര്യങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ശരിയാണ്, നോക്കി മാത്രം പബ്ലിഷ് ചെയ്യാം.')],
 'എഐ സഹായിയാണ്\nമുൻപോട്ട് നയിക്കേണ്ടത് നമ്മൾ', topics.CTAS['aic'][0], theme='new',
 cap_ml='ബിസിനസ് തിരക്കുകളിൽ എഐ ടൂളുകൾ എങ്ങനെ കൃത്യമായി ഉപയോഗിക്കാം? ഇത് എല്ലാവർക്കും ഉപകാരപ്പെടും.',
 cap_en='How busy business owners can use AI for content without losing quality.',
 cap_mg='Business thirakkano? AI content automation engane cheyyam.')
