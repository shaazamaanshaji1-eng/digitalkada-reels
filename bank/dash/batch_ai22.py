# dash: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd112', 'owner_abroad', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിന്റെ\nസെയിൽസ് അറിയണോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ കടയിലെ വിവരങ്ങൾ അറിയാൻ ഡാഷ്ബോർഡ് വേണോ?'), ('V', 'V', 'ഷഹാനേ, അതെ, ഫോണിൽ ഒറ്റ സ്ക്രീനിൽ ദിവസത്തെ കണക്കുകൾ തത്സമയം കാണാം.'), ('A', 'A', 'അതിന് കടയിൽ പ്രത്യേകം വിവരങ്ങൾ ടൈപ്പ് ചെയ്ത് നൽകേണ്ടി വരുമോ?'), ('V', 'wide', 'വേണ്ട, നിലവിലുള്ള ബില്ലിങ് സിസ്റ്റത്തിൽ നിന്ന് വിവരങ്ങൾ സ്വയം വരും.'), ('V', 'V', 'സെയിൽസും ഇൻക്വയറിയും എവിടെയിരുന്നും കൃത്യമായി മനസ്സിലാക്കാം.'), ('A', 'wide', 'ഇനി ഫോൺ വിളിച്ച് സമയം കളയേണ്ട ആവശ്യമുണ്ടാവില്ല.')],
 'ഗൾഫിലിരുന്ന് ബിസിനസ് കാണാം\nഡാഷ്ബോർഡ് കൂടെയുണ്ടെങ്കിൽ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിന്റെ വിവരങ്ങൾ കാണാം. ഫോണിൽ ഒറ്റ സ്ക്രീനിൽ ദിവസത്തെ കണക്കുകൾ ലഭിക്കും. ഇത് ആവശ്യമുള്ള പ്രവാസി സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Track your business sales from abroad on a single phone screen. Share this reel with a friend working in the Gulf.',
 cap_mg='Gulf-il irunnu naattile shop-inte sales phone-il kaanam. Ee reel pravasi aya suhruthukalkku ayachu kodukkoo.')

duo('dbd114', 'restaurant', 'A', 'cafe', 'റെസ്റ്റോറന്റിലെ വിൽപന ഫോണിൽ\nകാണാൻ സാധിക്കുമോ?', [('A', 'wide', 'റോഷാ, റെസ്റ്റോറന്റിൽ ദിവസവും കൂടുതൽ വിൽക്കുന്ന ഐറ്റംസ് ഫോണിൽ കാണാമോ?'), ('V', 'V', 'ആൽവിനേ, തീർച്ചയായും, കൗണ്ടർ കണക്കുകൾ ഡാഷ്ബോർഡിൽ തത്സമയം വരും.'), ('A', 'A', 'ഡാഷ്ബോർഡ് ഉണ്ടാക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ഏതൊക്കെ കണക്കുകളാണ് ദിവസവും നോക്കേണ്ടതെന്ന് ആദ്യം തീരുമാനിക്കണം.'), ('V', 'V', 'നിങ്ങളുടെ ബില്ലിങ് രീതിക്ക് അനുസരിച്ചാണ് ഫോർമാറ്റ് തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ആവശ്യമുള്ള ഡാറ്റ മാത്രം ഉൾപ്പെടുത്തി പ്ലാൻ ചെയ്യാം.')],
 'ബിസിനസ് വിവരങ്ങൾ വിരൽത്തുമ്പിൽ\nറെസ്റ്റോറന്റ് ഭരണം എളുപ്പത്തിൽ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='റെസ്റ്റോറന്റ് ബില്ലിങ് വിവരങ്ങൾ ഫോണിൽ തത്സമയം കാണാം. വിൽപന വിവരങ്ങൾ കൃത്യമായി വിലയിരുത്താം. കൂടുതൽ അറിയാൻ മെസ്സേജ് അയക്കൂ?',
 cap_en='Track restaurant sales and daily top items directly on your smartphone screen. Send a message to learn more?',
 cap_mg='Restaurant sales phone-il thalsamayam kaanam. Kooduthal ariyan message ayakkoo?')
