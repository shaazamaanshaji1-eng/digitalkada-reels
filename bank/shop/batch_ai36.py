# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd166', 'nri_seller', 'B', 'gulfoffice', 'ഹോം ബേക്കർക്ക് വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'ആസിഫേ, ഹോം ബേക്കർക്ക് വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'ഷഹാനേ, ഉൽപ്പന്നങ്ങൾ കാണിക്കാൻ സ്വന്തം പേജ് നല്ലതാണ്.'), ('A', 'A', 'ഓർഡറുകൾ എങ്ങനെ കിട്ടും?'), ('V', 'wide', 'ഫോട്ടോയും വിലയും കണ്ടാൽ ആളുകൾ നേരിട്ട് വാങ്ങും.'), ('V', 'V', 'സ്റ്റോക്ക് വിവരങ്ങളും കൃത്യമായി നൽകാം.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്പെടും.')],
 'സ്വന്തം സൈറ്റ്\nതുടങ്ങൂ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഹോം ബേക്കർമാർക്ക് സ്വന്തമായി വെബ്സൈറ്റ് ആവശ്യമുണ്ടോ? ബിസിനസ് വളർത്താൻ ഇത് എങ്ങനെ സഹായിക്കും?',
 cap_en='Do home bakers need their own website? How does it help in growing the business?',
 cap_mg='Home bakermarkku swanthamai website avashyamundo? Business valarthan ithu engane sahayıkkum?')
