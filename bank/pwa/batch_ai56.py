# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd231', 'small_shop', 'B', 'shop', 'കമ്പ്യൂട്ടറിലും ഫോണിലും\nഒരേ വെബ്സൈറ്റ് മതിയോ?', [('A', 'wide', 'സുരേഷേ, കമ്പ്യൂട്ടറിനും ഫോണിനും വേറെ വേറെ സിസ്റ്റം ചെയ്യേണ്ടി വരുമോ?'), ('V', 'V', 'ബിനൂ, ഇല്ല, പിഡബ്ല്യുഎ ചെയ്താൽ ഫോണിലും സിസ്റ്റത്തിലും ഒരേപോലെ ഉപയോഗിക്കാം.'), ('A', 'A', 'അപ്പോൾ മെയിന്റനൻസ് എളുപ്പമാകുമല്ലോ?'), ('V', 'wide', 'അതെ, ഒരു കോഡ് മാത്രം അപ്ഡേറ്റ് ചെയ്താൽ എല്ലാ പ്ലാറ്റ്ഫോമിലും മാറും.'), ('V', 'V', 'വേറെ വേറെ ആപ്പുകൾ നിർമ്മിക്കുന്ന സമയം ലാഭിക്കാം.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഫോണിനും കമ്പ്യൂട്ടറിനും പ്രത്യേകം ആപ്പുകൾ നിർമ്മിക്കാതെ പിഡബ്ല്യുഎ വഴി എല്ലാം ഒന്നാക്കാം. മെയിന്റനൻസ് ജോലി വളരെ കുറയും. പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Single build of PWA works across mobile phones and desktop computers. Saves development effort and maintenance time. Send this to a friend starting a shop.',
 cap_mg='Computer-ilum phone-ilum ore website mathiyo? Single PWA mathi ellayidathum work cheyyaan. Puthiya kada thudangunna koottukaaranu ithu ayachu kodukkoo.')

duo('pwt232', 'service_business', 'B', 'office', '3 കാര്യം:\nPWA നിർമ്മിക്കും മുൻപ്', [('A', 'wide', 'രാഹുലേ, സർവീസ് വെബ്സൈറ്റ് പിഡബ്ല്യുഎ ആക്കും മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം ഓഫ്\u200cലൈനിൽ എന്തൊക്കെ കാണിക്കണം എന്ന് കൃത്യമായി തീരുമാനിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഫോണിലെ ക്യാമറയോ ലൊക്കേഷനോ വലിയ രീതിയിൽ ആവശ്യമുണ്ടോ എന്ന് നോക്കണം.'), ('V', 'V', 'മൂന്നാമതായി ആവശ്യമായ പേജുകളുടെ അടിസ്ഥാനത്തിൽ മാത്രം പ്ലാൻ ചെയ്യുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെച്ച് ഡെവലപ്പറോടു സംസാരിക്കാം.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്ത്\nതുടക്കം കുറിക്കൂ', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='പിഡബ്ല്യുഎ നിർമ്മിക്കാൻ പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ആവശ്യമുള്ള ഫീച്ചറുകൾ നേരത്തെ തീരുമാനിക്കുന്നത് പ്രോജക്ട് എളുപ്പമാക്കും. നിങ്ങൾ ഇത് പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Consider these 3 things before developing a PWA for your service business. Plan offline requirements and features in advance. Have you planned your PWA features?',
 cap_mg='3 kaaryam: PWA nirmmikkum munpu. Offline kaaryangalum avashyamulla features-um nerathe plan cheyyuka. Ningal ithu plan cheithitto?')

