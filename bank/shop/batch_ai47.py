# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd207', 'boutique', 'B', 'shop', 'ഓൺലൈൻ ഷോപ്പ് തുടങ്ങും മുൻപ് അറിയാൻ', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ പ്രോഡക്റ്റുകൾ വ്യക്തമായി ഫോട്ടോ എടുക്കണം.'), ('A', 'A', 'അതിനു ശേഷം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'വിലയും സ്റ്റോക്ക് വിവരങ്ങളും കൃത്യമായി ലിസ്റ്റ് ചെയ്യുക.'), ('V', 'V', 'തുടർന്ന് പേയ്മെന്റ് രീതിയും ഡെലിവറിയും സെറ്റ് ചെയ്യാം.'), ('A', 'wide', 'ഇത് വളരെ സഹായകരമായ വിവരമാണ്.')],
 'പദ്ധതി തയ്യാറാക്കി\nതുടങ്ങുക', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് ആരംഭിക്കാൻ ആവശ്യമായ അടിസ്ഥാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഫോട്ടോയും വിലയും മുതൽ ഡെലിവറി വരെ. സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Basic steps to start an online shop from scratch. Share this useful tip with friends.',
 cap_mg='Online shop thudangaanulla adiyanthara karyangal. Basic steps for online business. Share this with friends.')

