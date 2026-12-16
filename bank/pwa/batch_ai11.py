# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd039', 'small_shop', 'A', 'shop', 'വെബ്സൈറ്റ് ആപ്പ് പോലെ സ്ക്രീനിൽ വരുമോ?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയ്ക്ക് ഒരു ആപ്പ് വേണം, പക്ഷെ പ്ലേ സ്റ്റോർ വഴി തന്നെ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, വേണ്ട, പിഡബ്ല്യുഎ വഴി വെബ്സൈറ്റ് തന്നെ ആപ്പ് പോലെ ഹോം സ്ക്രീനിൽ സേവ് ചെയ്യാം.'), ('A', 'A', 'അപ്പൊ പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഒന്നും വേണ്ടേ?'), ('V', 'wide', 'ഒരു അപ്രൂവലും വേണ്ട, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഫോണിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'ആപ്പിന്റെ അതേ അനുഭവം കസ്റ്റമർക്ക് ബ്രൗസർ വഴിയും ലഭിക്കും.'), ('A', 'wide', 'ഇത് കസ്റ്റമേഴ്സിന് ഉപയോഗിക്കാൻ വളരെ എളുപ്പമാണല്ലോ!')],
 'പ്ലേ സ്റ്റോർ വേണ്ട\nപിഡബ്ല്യുഎ മതി', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് വെബ്സൈറ്റും ആപ്പും ഒരുമിച്ച് വേണോ? പിഡബ്ല്യുഎ ടെക്നോളജി ഉപയോഗിച്ച് എളുപ്പത്തിൽ ആപ്പ് പോലെ ഉപയോഗിക്കാം. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Want an app experience without Play Store listing? PWA makes your website work like an app on mobile devices. What are your thoughts on this?',
 cap_mg='Ningale business-nu app pole use cheyyaan PWA mathiyo? Play Store illathe thaane app aakaam. Ningalkku ithine patti ariyano?')

duo('pwd044', 'small_shop', 'B', 'teashop', 'ആപ്പ് വലിപ്പം കാരണം ഫോൺ ഹാങ് ആകുമോ?', [('A', 'wide', 'വിഷ്ണൂ, കടയുടെ ആപ്പ് ഡൗൺലോഡ് ചെയ്യാൻ സ്റ്റോറേജ് ഇല്ലെന്ന് കസ്റ്റമർ പരാതി പറയാറുണ്ട്.'), ('V', 'V', 'അനൂ, പിഡബ്ല്യുഎ ആണെങ്കിൽ വലിപ്പം വളരെ കുറവാണ്, എംബി കളയേണ്ട കാര്യമില്ല.'), ('A', 'A', 'അപ്പോ ഫോൺ മെമ്മറി തീരുന്ന പ്രശ്നം വരില്ലേ?'), ('V', 'wide', 'ഇല്ല, വെബ്സൈറ്റ് ലിങ്ക് വഴി വളരെ ചെറിയ സ്പേസ് മാത്രമാണ് ഇത് ഉപയോഗിക്കുന്നത്.'), ('V', 'V', 'ഏത് സാധാരണ ഫോണിലും ഇത് വളരെ വേഗത്തിൽ ഓപ്പൺ ആകും.'), ('A', 'wide', 'എന്നാൽ എല്ലാ കസ്റ്റമേഴ്സിനും ഇത് എളുപ്പത്തിൽ ഇൻസ്റ്റാൾ ചെയ്യാം!')],
 'കുറഞ്ഞ സ്റ്റോറേജ്\nവേഗത്തിൽ ഇൻസ്റ്റാൾ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='വലിയ ആപ്പുകൾ ഡൗൺലോഡ് ചെയ്യാൻ മടിക്കുന്ന കസ്റ്റമേഴ്സിന് പിഡബ്ല്യുഎ മികച്ച പരിഹാരമാണ്. ഫോൺ മെമ്മറി നഷ്ടപ്പെടാതെ വേഗത്തിൽ ഉപയോഗിക്കാം. ഈ പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='PWAs require very low storage space compared to traditional apps. Easy for customers to save and access instantly. Send this to a friend starting a shop.',
 cap_mg='App storage kuravu mathiyo? PWA vazhi memory pogaathe use cheyyaam. Ee thudangunna koottukaaranu ayachu kodukkoo.')

