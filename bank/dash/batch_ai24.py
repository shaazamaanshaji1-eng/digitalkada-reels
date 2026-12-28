# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd123', 'restaurant', 'B', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് വിഭവമാണ് കൂടുതൽ?', [('A', 'wide', 'റോഷാ, ഏത് ഫുഡ് ആണ് കൂടുതൽ വിൽക്കുന്നതെന്ന് അറിയാമോ?'), ('V', 'V', 'ആൽവിനേ, ഡാഷ്ബോർഡ് നോക്കിയാൽ കൃത്യമായി മനസ്സിലാക്കാം.'), ('A', 'A', 'ഇത് ഫോണിൽ കിട്ടുമോ?'), ('V', 'wide', 'തീർച്ചയായും, എവിടെയാണെങ്കിലും ഫോണിൽ കാണാം.'), ('V', 'V', 'ഇത് വഴി സ്റ്റോക്ക് കൃത്യമായി കൈകാര്യം ചെയ്യാൻ പറ്റും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നോക്കാം.')],
 'ഏത് ഫുഡ്\nകൂടുതൽ വിൽക്കുന്നു', topics.CTAS['dash'][0], theme='crm',
 cap_ml='റസ്റ്റോറന്റിലെ വിൽപന വിവരങ്ങൾ ഫോണിൽ തത്സമയം കാണാം.',
 cap_en='Check your restaurant food sales directly on your phone.',
 cap_mg='Restaurant sales details kaanaan ee vazhi nokku.')
