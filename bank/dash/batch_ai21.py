# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd111', 'owner_abroad', 'B', 'home', 'നാട്ടിലെ ബിസിനസ് വിൽപന\nഫോണിൽ നേരിട്ട് കാണാൻ പറ്റുമോ?', [('A', 'wide', 'അരുണേ, ഞാൻ ഗൾഫിലാണ്, നാട്ടിലെ കടയിലെ ഓരോ ദിവസത്തെയും വിൽപന കാണാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ഒരു കസ്റ്റം ഡാഷ്ബോർഡ് വഴി ഫോണിൽ തത്സമയം വിവരങ്ങൾ ലഭിക്കും.'), ('A', 'A', 'ഇത് ചെയ്യാൻ ഒരുപാട് സാങ്കേതിക അറിവ് വേണോ?'), ('V', 'wide', 'വേണ്ട, വളരെ ലളിതമായ ഒരു ലിങ്ക് വഴി ആർക്കും ഉപയോഗിക്കാൻ സാധിക്കും.'), ('V', 'V', 'നിങ്ങളുടെ ബില്ലിംഗ് സിസ്റ്റത്തിൽ നിന്നുള്ള വിവരങ്ങൾ ഓട്ടോമാറ്റിക് ആയി ഇതിൽ അപ്ഡേറ്റ് ആകും.'), ('A', 'wide', 'നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന എന്റെ സുഹൃത്തിന് ഇതൊന്ന് അയച്ചു കൊടുക്കട്ടെ.')],
 'നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസികൾക്ക് ഈ വിവരം ഉപകാരപ്പെടും. വിൽപന വിവരങ്ങൾ ലോകത്ത് എവിടെയിരുന്നും കാണാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="NRIs starting a business in Kerala can now track everything live. A custom dashboard brings your shop's data to your phone. Send this to a friend planning to start a shop in Kerala.",
 cap_mg='Nattil business thudangan aagrahikkunna pravasikalayi ee video share cheyyoo. Sales details phone-il thanne kaanan dashboard sahayikkum. Nattil shop thudangunna suhruthinu ithu ayachu kodukkuka.')
