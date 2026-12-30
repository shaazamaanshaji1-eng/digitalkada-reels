# bill: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld172', 'service_business', 'A', 'office', 'ആര് പണം തന്നു, ആര് തന്നില്ല \nഎന്ന് എങ്ങനെ ട്രാക്ക് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, സർവീസ് കഴിഞ്ഞിട്ട് പലരും പണം തരാൻ വൈകുന്നു, ഇത് ട്രാക്ക് ചെയ്യാൻ എളുപ്പവഴിയുണ്ടോ?'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ ബില്ലിംഗ് സിസ്റ്റം ഉണ്ടെങ്കിൽ ആര് പണം തന്നു എന്ന് പെട്ടെന്ന് അറിയാം.'), ('A', 'A', 'ഓരോരുത്തരെയും വിളിച്ച് ചോദിക്കേണ്ടി വരില്ലേ?'), ('V', 'wide', 'വേണ്ട, പേയ്മെന്റ് നടന്നാലുടൻ നിങ്ങളുടെ ഡാഷ്ബോർഡിൽ അത് അപ്ഡേറ്റ് ആകും.'), ('V', 'V', 'പെൻഡിങ് ലിസ്റ്റ് നോക്കി അവർക്ക് മാത്രം റിമൈൻഡർ അയക്കാനും ഇതിലൂടെ പറ്റും.'), ('A', 'wide', 'അത് കൊള്ളാം, സമയം ഒരുപാട് ലാഭിക്കാം.')],
 'പേയ്മെന്റ് ട്രാക്കിംഗ് \nഇനി സിമ്പിൾ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സർവീസ് ബിസിനസ്സിൽ പേയ്മെന്റ് ട്രാക്കിംഗ് ബുദ്ധിമുട്ടാണോ? ഓൺലൈൻ ബില്ലിംഗ് വഴി ആര് പണം തന്നു എന്ന് കൃത്യമായി മനസ്സിലാക്കാം. ഈ വീഡിയോ ഉപകാരപ്പെട്ടോ?',
 cap_en="Track your business payments easily with an online billing system. No more manual checking of who paid and who didn't. Is your payment tracking manual?",
 cap_mg='Aaru panam thannu ennu track cheyyan budhimuttundo? Online billing system vazhi ithu mikaichathaakkam. Ee video upakarapradham aano?')

duo('bld175', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്സിന് \nഓൺലൈൻ ബില്ലിംഗ് വേണോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സ് നോക്കുമ്പോൾ ബില്ലിംഗ് എങ്ങനെ മാനേജ് ചെയ്യും?'), ('V', 'V', 'ഷഹാനേ, ക്ലൗഡ് അധിഷ്ഠിത ബില്ലിംഗ് സിസ്റ്റം ഉണ്ടെങ്കിൽ എവിടെയിരുന്നും ബില്ലുകൾ കാണാം.'), ('A', 'A', 'സ്റ്റാഫ് ഇടുന്ന ബില്ലുകൾ എനിക്ക് ഉടനെ കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ഓരോ സെയിൽ നടക്കുമ്പോഴും നിങ്ങൾക്ക് ലൈവ് അപ്ഡേറ്റ് ലഭിക്കും.'), ('V', 'V', 'മാസാവസാനമുള്ള കണക്കെടുപ്പ് ഇത് വഴി വളരെ എളുപ്പമാകും.'), ('A', 'wide', 'ഇനി നാട്ടിലെ കണക്കുകൾ ഓർത്ത് ടെൻഷൻ വേണ്ടല്ലോ.')],
 'പ്രവാസികൾക്ക് നാട്ടിലെ \nബിസിനസ്സ് നിയന്ത്രിക്കാം', topics.CTAS['bill'][0], theme='crm',
 cap_ml='പ്രവാസികൾക്ക് നാട്ടിലെ ബിസിനസ്സ് കാര്യങ്ങൾ എളുപ്പത്തിൽ നിയന്ത്രിക്കാൻ ഓൺലൈൻ ബില്ലിംഗ് സഹായിക്കും. ലൈവ് അപ്ഡേറ്റുകൾ വഴി സുതാര്യത ഉറപ്പാക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Manage your Kerala business from abroad with cloud-based billing. Get live updates on every sale. Send this to a friend in Gulf who has a business in Kerala.',
 cap_mg='Gulf-il irunnu nattile business manage cheyyan online billing sahayikkum. Live updates labhikkan ithu nallathaanu. Nattil business ulla kootukaarkku ayachu kodukkoo.')

duo('bld176', 'shop_owner', 'B', 'teashop', 'കസ്റ്റമർക്ക് ഓൺലൈൻ \nബില്ല് നൽകുന്നത് എങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, കടയിൽ വരുന്നവർക്ക് പേപ്പർ ബില്ലിന് പകരം ഓൺലൈൻ ബില്ല് നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, പറ്റും, ബില്ല് തയ്യാറാക്കി അവരുടെ ഫോണിലേക്ക് മെസേജ് ആയി അയക്കാം.'), ('A', 'A', 'ഇത് ചെയ്യാൻ വലിയ മെഷീനുകൾ കടയിൽ വേണോ?'), ('V', 'wide', 'വേണ്ട, ഒരു ഫോണോ ടാബ്\u200cലെറ്റോ ഉണ്ടെങ്കിൽ തന്നെ ഇത് ചെയ്യാം.'), ('V', 'V', 'ബില്ലുകൾ നഷ്ടപ്പെട്ടു പോകാതെ സൂക്ഷിക്കാനും കസ്റ്റമർക്ക് ഇത് എളുപ്പമാണ്.'), ('A', 'wide', 'ഇതൊരു നല്ല മാറ്റമാണല്ലോ, നമുക്ക് നോക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന \nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ കടയിൽ പേപ്പർ ബില്ലുകൾക്ക് പകരം ഡിജിറ്റൽ ബില്ലുകൾ നൽകി തുടങ്ങാം. കൂടുതൽ പ്രൊഫഷണൽ ആകാൻ ഈ രീതി സഹായിക്കും. പുതിയ കട തുടങ്ങുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Switch to digital bills in your shop for a better customer experience. No need for expensive machines. Send this to someone starting a new shop.',
 cap_mg='Shop-il digital bill nalkunnathu engane? Paper bill ozhivakki ee reethi thudangam. Puthiya shop thudangunna kootukaarkku ithu ayachu kodukkoo.')

