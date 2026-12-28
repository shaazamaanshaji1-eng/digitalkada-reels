# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd218', 'small_shop', 'B', 'teashop', 'ഗൾഫിലുള്ളവർക്ക്\nഏതാണ് നല്ലത്?', [('A', 'wide', 'വിഷ്ണൂ, ഗൾഫിൽ പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് ആപ്പ് വേണോ വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'അനൂ, തുടങ്ങുമ്പോൾ ഒരു പിഡബ്ല്യുഎ വെബ്സൈറ്റ് ചെയ്യുന്നതാണ് ഏറ്റവും ലാഭകരം.'), ('A', 'A', 'അതെന്താണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'ആപ്പിനെ അപേക്ഷിച്ച് ഡെവലപ്മെന്റ് എളുപ്പമാണ്, കസ്റ്റമർക്ക് ഡൗൺലോഡ് ചെയ്യാനും എളുപ്പമാണ്.'), ('V', 'V', 'ലിങ്ക് അയച്ചു കൊടുത്താൽ അവർക്ക് പെട്ടെന്ന് ഫോണിൽ സേവ് ചെയ്യാമല്ലോ.'), ('A', 'wide', 'ശരിയാണ്, പ്രവാസികൾക്ക് ഇത് അയച്ചു കൊടുക്കാൻ എളുപ്പമാണ്.')],
 'ഗൾഫിലെ സുഹൃത്തിന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഗൾഫിൽ ബിസിനസ് തുടങ്ങുന്നവർക്ക് ഒരു പിഡബ്ല്യുഎ വെബ്സൈറ്റ് വലിയ മുതൽക്കൂട്ടാകും. കസ്റ്റമർക്ക് പെട്ടെന്ന് ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാൻ സാധിക്കും. ഈ വിവരം ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='A PWA website is a great asset for those starting a business in the Gulf. Customers can easily install it on their phones. Send this to your friend in the Gulf.',
 cap_mg='Gulf-il business thudangunnavarkku oru PWA website valiya muthalkkoottagum. Customerkku pettannu phonil install cheyyan sadhikkum. Ee vivaram Gulf-ilulla ningalude suhruthinu ayachu kodukkoo.')

