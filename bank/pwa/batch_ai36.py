# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd153', 'small_shop', 'A', 'shop', 'ഹെവി ഫീച്ചറുകൾക്ക് പിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'സുരേഷേ, എല്ലാ കാര്യങ്ങൾക്കും പിഡബ്ല്യുഎ മാത്രം മതിയോ?'), ('V', 'V', 'ബിനൂ, വലിയ ഹെവി ഫീച്ചറുകൾക്ക് നേറ്റീവ് ആപ്പ് തന്നെ വേണ്ടിവരും.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ വരുന്നത്?'), ('V', 'wide', 'ഫോണിന്റെ ഹാർഡ്\u200cവെയർ ഫുൾ ആയി ഉപയോഗിക്കാൻ ചിലപ്പോൾ ആപ്പ് വേണം.'), ('V', 'V', 'നിങ്ങളുടെ ബിസിനസ് ആവശ്യത്തിന് ഏതാണ് വേണ്ടത് എന്ന് നോക്കി ചെയ്യുക.'), ('A', 'wide', 'ഞാൻ ഒന്ന് ആലോചിച്ചു നോക്കട്ടെ.')],
 'ആവശ്യത്തിനനുസരിച്ച് ശരിയായ\nരീതി തിരഞ്ഞെടുക്കുക.', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഏത് ആവശ്യത്തിനാണ് പിഡബ്ല്യുഎ അനുയോജ്യം എന്ന് അറിയുക.',
 cap_en='Know when PWA is suitable for your business.',
 cap_mg='Ethu aavashyathinaanu PWA anuyoojyam ennu ariyuuka.')
