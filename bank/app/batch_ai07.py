# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd036', 'startup_founder', 'B', 'cafe', 'വെബ്സൈറ്റ് മതിയോ, ആപ്പ് വേണോ?', [('A', 'wide', 'റോഷാ, ഡൗൺലോഡ് ചെയ്യാൻ ഇടയിലാക്കി കസ്റ്റമർ പോകും.'), ('V', 'V', 'ആൽവിനേ, പിന്നെ ആപ്പ് വേണോ എന്ന് ചോദിക്കും.'), ('A', 'A', 'മുൻപ് ഉപയോഗിക്കാൻ എളുപ്പമാണോ നോക്കൂ.'), ('V', 'wide', 'ഇൻസ്റ്റാൾ ചെയ്യാൻ ആവശ്യമില്ലെങ്കിൽ വെബ്സൈറ്റ് മതി.')],
 'ആവശ്യമില്ലെങ്കിൽ\nവെബ്സൈറ്റ് മതി.', topics.CTAS['app'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ? കസ്റ്റമർ ഇൻസ്റ്റാൾ ചെയ്യാൻ താൽപര്യമില്ലെങ്കിൽ പിഡബ്ല്യുഎ മനസ്സിലാക്കൂ. നിങ്ങളുടെ ബിസിനസിന് വെബ്സൈറ്റ് മതിയാണോ?',
 cap_en="Do you need an app or is a website enough? If customers don't want to install, understand PWA. Is a website enough for your business?",
 cap_mg='Ningalkku app venaayayayilo athavag webbsite mathiyo? Customer install cheyyan thalparam illenkil pwa maanasilaakku. Ningalkku webbsite mathi ayilo?')

duo('apd038', 'institute', 'A', 'classroom', 'പിഡബ്ല്യുഎ എന്താണ്? 15 സെക്കൻഡിൽ', [('A', 'wide', 'ആദർശേ, ആപ്പ് പോലെ തോന്നും, പക്ഷേ ഇൻസ്റ്റാൾ വേണ്ട.'), ('V', 'V', 'നിമ്മീ, ഇൻസ്റ്റാൾ ചെയ്യാൻ ആളുകൾ മടിക്കാൻ ഇല്ല.'), ('A', 'A', 'വെബ്സൈറ്റിൽ നിന്ന് തുറന്നു തന്നേക്കും.'), ('V', 'wide', 'ഉപയോഗിക്കാൻ എളുപ്പമാണ്, സ്റ്റോർ വേണ്ട.')],
 'ഇൻസ്റ്റാൾ വേണ്ട\nമനസ്സിലാക്കൂ.', topics.CTAS['app'][0], theme='new',
 cap_ml='പിഡബ്ലേയുഎ ആപ്പിനും വെബ്സൈറ്റിനും ഇടയിലുള്ള കർണ്ണലാണ്. ഇൻസ്റ്റാൾ ചെയ്യാതെ ഉപയോഗിക്കാം. നിങ്ങളുടെ ഇൻസ്റ്റിറ്റൂട്ടിന് പിഡബ്ലേയുഎ വേണോ?',
 cap_en='PWA is the middle ground between app and website. Use it without installing. Do you need PWA for your institute?',
 cap_mg='PWA appum websitesum idayilum karantal. Install cheyyathe upayogikkam. Ningalkku PWA venamo?')

duo('apt042', 'delivery_business', 'B', 'canteen', '3 കാര്യം: ആപ്പ് തുടങ്ങുമ്പോൾ', [('A', 'wide', 'അമലേ, ആപ്പ് ചെയ്യാൻ മുൻപ് ചോദിക്കണം.'), ('V', 'V', 'ആതിരേ, എന്തൊക്കെ ചോദിക്കണം?'), ('A', 'A', 'ഉപയോഗിക്കുന്നവർ ആരാണ്, എന്തിനാണ്.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വ്യക്തമാക്കണം.')],
 'ചോദിച്ചാൽ\nപിഴവ് ഇല്ല.', topics.CTAS['app'][0], theme='tip',
 cap_ml='ആപ്പ് തുടങ്ങുന്നതിന് മുൻപ് 3 ചോദ്യങ്ങൾ ചോദിക്കുക. ആരാണ് ഉപയോഗിക്കുന്നത്, എന്തിനാണ്, എങ്ങനെ ഉപയോഗിക്കും. നിങ്ങളുടെ ആപ്പ് പദ്ധതിക്ക് ഇത് ധ്യാനിക്കുന്നുണ്ടോ?',
 cap_en='Ask 3 questions before starting an app. Who uses it, why, and how. Are you thinking about this for your app plan?',
 cap_mg='App thudangunthinu mumpu 3 chodyangal chodikuka. Aaran upayogikkunathu, enthine, engane upayogikkum. Ningalkku app ppathikke idu dhyanikkunillente?')

