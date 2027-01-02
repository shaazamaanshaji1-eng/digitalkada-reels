# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd349', 'spices_export', 'A', 'office', 'പേയ്മെന്റ് ഗേറ്റ്വേ എന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, പേയ്മെന്റ് ഗേറ്റ്വേ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, യുപിഐയും കാർഡുകളും വഴിയുള്ള പണം വാങ്ങാനാണിത്.'), ('A', 'A', 'ഇതിന് എന്തെങ്കിലും ചെലവുണ്ടോ?'), ('V', 'wide', 'ഓരോ ഇടപാടിനും ചെറിയ ഫീസ് വരാം.'), ('V', 'V', 'തുടങ്ങാൻ കെവൈസി രേഖകൾ നിർബന്ധമാണ്.'), ('A', 'wide', 'ഞാൻ ഇത് ശരിയാക്കാം.')],
 'പേയ്മെന്റ് ഗേറ്റ്വേ\nശരിയായി തുടങ്ങാം', topics.CTAS['shop'][0], theme='new',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്വേ എങ്ങനെ പ്രവർത്തിക്കുന്നു? ഓരോ ഇടപാടിനും ഫീസും കെവൈസി രേഖകളും ആവശ്യമാണ്.',
 cap_en='How does payment gateway work? Understand fees and KYC.',
 cap_mg='Payment gateway enthaanu? Transaction fee, KYC ellam ariyanam.')
