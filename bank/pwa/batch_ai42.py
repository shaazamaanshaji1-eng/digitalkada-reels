# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd178', 'service_business', 'B', 'office', 'ഐഫോണിലും ഈ സംവിധാനം കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ഐഫോണിലും ഈ സംവിധാനം കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, ഐഫോണിലും ഹോം സ്ക്രീനിൽ വെബ്സൈറ്റ് വെക്കാം.'), ('A', 'A', 'അതുവഴി നോട്ടിഫിക്കേഷൻ വരുമോ?'), ('V', 'wide', 'പുതിയ ഐഒഎസ് അപ്ഡേറ്റുകളിൽ അതും സപ്പോർട്ട് ചെയ്യും.'), ('V', 'V', 'ആൻഡ്രോയിഡിലും ഐഫോണിലും ഒരേ കോഡ് മതിയാകും.'), ('A', 'wide', 'രണ്ട് ഫോണിലും വർക്ക് ചെയ്യുമല്ലോ അല്ലേ.')],
 'ഐഫോൺ യൂസേഴ്സിനും\nഈ സൗകര്യം ഉപയോഗിക്കാം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഐഫോണിൽ ഇത് വർക്ക് ചെയ്യുമോ എന്ന സംശയമാണോ? ഹോം സ്ക്രീനിൽ ആപ്പ് പോലെ വെക്കാം. ഐഫോൺ ഉപയോഗിക്കുന്ന കൂട്ടുകാരൻ ഉണ്ടോ?',
 cap_en='Doubting if this works on iPhone? Can put on home screen like an app. Know someone using an iPhone?',
 cap_mg='iPhone-il ithu work cheyyumo enna samshayamaano? Home screen-il app pole vekkam. iPhone upayogikkunna kootukaaran undo?')
