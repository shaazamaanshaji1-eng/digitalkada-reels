# bill: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld211', 'freelancer', 'A', 'home', 'ക്ലയന്റിന് വാട്സാപ്പിൽ\nഓട്ടോമാറ്റിക് റസീപ്റ്റ് നൽകണോ?', [('A', 'wide', 'അരുണേ, ഞാൻ ചെയ്യുന്ന വർക്കുകൾക്ക് പണം കിട്ടുമ്പോൾ തന്നെ റസീപ്റ്റ് അയക്കാൻ വഴി ഉണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ഉണ്ട്, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വഴി പണം വരുമ്പോൾ കസ്റ്റമർക്ക് ഓട്ടോമാറ്റിക് ആയി റസീപ്റ്റ് പോകും.'), ('A', 'A', 'അതിൽ നമ്മുടെ ബ്രാൻഡിംഗ് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, നിങ്ങളുടെ ലോഗോയും വിവരങ്ങളും വെച്ച് പ്രൊഫഷണൽ റസീപ്റ്റ് നൽകാം.'), ('V', 'V', 'ഇത് ക്ലയന്റുകൾക്ക് നിങ്ങളുടെ ബിസിനസ്സിലുള്ള വിശ്വാസം വർദ്ധിപ്പിക്കും.'), ('A', 'wide', 'ഇനി മാനുവൽ ആയി റസീപ്റ്റ് ഉണ്ടാക്കി സമയം കളയേണ്ടല്ലോ.')],
 'വിശ്വാസം കൂട്ടാൻ\nഡിജിറ്റൽ റസീപ്റ്റ് നൽകൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ഫ്രീലാൻസർമാർക്ക് തങ്ങളുടെ ക്ലയന്റുകൾക്ക് പ്രൊഫഷണൽ റസീപ്റ്റുകൾ ഓട്ടോമാറ്റിക് ആയി അയക്കാം. ഇത് നിങ്ങളുടെ ബിസിനസ്സിന്റെ വിശ്വാസ്യത വർദ്ധിപ്പിക്കുന്നു. ഇന്ന് തന്നെ ഡിജിറ്റൽ വഴി നോക്കൂ.',
 cap_en='Freelancers can now send professional receipts automatically to clients. This builds trust in your business. Explore digital options today.',
 cap_mg='Freelancer-markku thangalude client-ukalkku professional receipt-ukal automatic ayi ayakkam. Ith ningalude business-inte vishwasayatha vardhippikkunnu.')

duo('bld212', 'shop_owner', 'B', 'teashop', 'ഈ വീഡിയോ പുതിയ\nഷോപ്പ് തുടങ്ങുന്നവർക്ക് അയക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ കട തുടങ്ങുമ്പോൾ ബില്ലിംഗ് എങ്ങനെ ഓൺലൈൻ ആക്കും?'), ('V', 'V', 'അനൂ, ആദ്യം നിങ്ങളുടെ ആവശ്യം എന്താണെന്ന് തീരുമാനിക്കണം, വെറും ബില്ലിംഗ് ആണോ അതോ പേയ്മെന്റ് കൂടി വേണോ എന്ന്.'), ('A', 'A', 'ഇതിന്റെ ചിലവ് എങ്ങനെയാണ് വരുന്നത്?'), ('V', 'wide', 'അത് നിങ്ങൾ തിരഞ്ഞെടുക്കുന്ന ഫീച്ചറുകൾക്കും സിസ്റ്റത്തിനും അനുസരിച്ച് മാറും.'), ('V', 'V', 'തുടങ്ങുന്നതിന് മുൻപ് ഏതൊക്കെ ഫീച്ചറുകൾ വേണമെന്ന് ലിസ്റ്റ് ചെയ്യുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ഇത് എന്റെ കൂട്ടുകാരനും ഉപകാരപ്പെടും.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='പുതിയ കട തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നവർക്ക് ബില്ലിംഗ് സിസ്റ്റത്തെ കുറിച്ച് കൃത്യമായ ധാരണ വേണം. ഫീച്ചറുകൾക്ക് അനുസരിച്ചാണ് ഇതിന്റെ രീതികൾ മാറുന്നത്. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Those planning to start a new shop need a clear idea about billing systems. Features determine the setup. Send this video to your friend.',
 cap_mg='Puthiya kada thudangan plan cheyyunnavarkku billing system-e kurichu krithyamaya dharana venam. Ee video ningalude suhruthinu ayachu kodukkoo.')

