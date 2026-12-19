# dash: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd100', 'restaurant', 'B', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് ഡാറ്റയാണ്\nഡാഷ്ബോർഡിൽ ആദ്യം കാണേണ്ടത്?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ഏതൊക്കെ വിവരങ്ങളാണ് ദിവസവും ഡാഷ്ബോർഡിൽ നോക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ദിവസേനയുള്ള ആകെ വിൽപനയും ഏറ്റവും കൂടുതൽ വിറ്റഴിക്കപ്പെട്ട വിഭവങ്ങളും കാണണം.'), ('A', 'A', 'ഏത് മെനുവാണ് കൂടുതൽ വിൽക്കുന്നത് എന്ന് ഇതിലൂടെ അറിയാമോ?'), ('V', 'wide', 'അതെ, ഓരോ സമയത്തെയും ഓർഡറുകൾ വിശകലനം ചെയ്ത് ഡാറ്റ സ്ക്രീനിൽ വരും.'), ('V', 'V', 'വേസ്റ്റ് കുറയ്ക്കാനും ആവശ്യമായ സാധനങ്ങൾ കൃത്യമായി കരുതാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് റസ്റ്റോറന്റ് നടത്തിപ്പ് കൂടുതൽ എളുപ്പമാക്കും.')],
 'റസ്റ്റോറന്റ് സെയിൽസ് ഡാറ്റ\nഡാഷ്ബോർഡിൽ ഒറ്റനോട്ടത്തിൽ കാണാം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='റസ്റ്റോറന്റിലെ ദിവസേനയുള്ള വിൽപ്പനയും കൂടുതൽ വിറ്റഴിയുന്ന മെനു വിവരങ്ങളും ഡാഷ്ബോർഡിൽ കാണാം. കൃത്യമായ പ്ലാനിംഗിന് ഇത് സഹായിക്കും. കമന്റ് ബോക്സിൽ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Track daily restaurant sales and popular menu items seamlessly on a customized dashboard screen. Comment below to learn how.',
 cap_mg='Restaurant-ile daily sales-um popular menu items-um dashboard-il kaanam. Krithyamaaya planning-nu ithu sahaayikkum. Comment-il choodhikkas.')
