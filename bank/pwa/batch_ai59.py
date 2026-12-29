# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd248', 'startup', 'A', 'gulfoffice', 'iPhone-യിൽ PWA work ചെയ്യുമോ?', [('A', 'wide', 'ആസിഫേ, ഐഫോണിൽ പിഡബ്ല്യുഎ കൃത്യമായി വർക്ക് ചെയ്യുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, ഹോം സ്ക്രീനിൽ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'ആപ്പിലെ പോലെ നോട്ടിഫിക്കേഷൻ കിട്ടുമോ?'), ('V', 'wide', 'ഐഒഎസ് പതിനാർ പോയിന്റ് നാലിന് ശേഷം അതും നടക്കും.'), ('V', 'V', 'ബ്രൗസർ വഴി എളുപ്പത്തിൽ ആക്\u200cസസ് ചെയ്യാം.'), ('A', 'wide', 'ഗൾഫിൽ ഉള്ള കസ്റ്റമേഴ്സിന് ഇത് ഉപകാരപ്പെടും.')],
 'ഐഫോണിലും പ്രവർത്തിക്കും\nപുതിയ സാങ്കേതികവിദ്യ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ഐഫോണിൽ പിഡബ്ല്യുഎ വർക്ക് ചെയ്യുമോ? ആപ്പിൾ ഫോണുകളിൽ ഇത് എങ്ങനെ ഉപയോഗിക്കാം എന്ന് പരിശോധിക്കാം.',
 cap_en="Does PWA work on iPhone? Let's check how to use this on Apple phones.",
 cap_mg='iPhone-il PWA work cheyyumo? Apple phones-il ithu eppadi use cheyyam ennu parishodhikkam.')
