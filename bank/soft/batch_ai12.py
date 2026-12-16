# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd057', 'agency', 'A', 'office', 'സ്റ്റാഫ് മാറിയാൽ ഡാറ്റ നഷ്ടപ്പെടുമോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് മാറിയാൽ ബിസിനസ് ഡാറ്റ\nനഷ്ടപ്പെടാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'നേഹേ, ശരിയായ രീതിയിലല്ലെങ്കിൽ ഡാറ്റ നഷ്ടപ്പെടാം.'), ('A', 'A', 'അത് എങ്ങനെ തടയാൻ കഴിയും?'), ('V', 'wide', 'എല്ലാ ഡാറ്റയും ഒരొറ്റ പോർട്ടലിൽ സേവ് ചെയ്യുക.'), ('V', 'V', 'ആർക്കും എപ്പോഴും വിവരങ്ങൾ ലഭിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഈ സംവിധാനം ഉടൻ നടപ്പിലാക്കാം.')],
 'ഡാറ്റ സുരക്ഷിതമായി\nഒരിടത്ത് സൂക്ഷിക്കുക', topics.CTAS['soft'][0], theme='faq',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ ഡാറ്റ സുരക്ഷിതമായി സൂക്ഷിക്കുന്നതിനുള്ള വഴികൾ.',
 cap_en='How to keep business data safe even when staff change.',
 cap_mg='Staff maariyaal business data nashtapedaathirikkaan ennu nokkaam.')
