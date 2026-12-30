# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd145', 'trader', 'B', 'shop', 'ഓണർ ദിവസവും നോക്കേണ്ട\n5 നമ്പറുകൾ ഏതെല്ലാം?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് ഓണർ എന്ന നിലയിൽ ഞാൻ ദിവസവും ശ്രദ്ധിക്കേണ്ട നമ്പറുകൾ ഏതാണ്?'), ('V', 'V', 'ബിനൂ, ആകെ വിൽപന, സ്റ്റോക്ക് അളവ്, പുതിയ അന്വേഷണങ്ങൾ എന്നിവ പ്രധാനമാണ്.'), ('A', 'A', 'ഇതെല്ലാം നോക്കാൻ കുറെ സമയം പോകില്ലേ?'), ('V', 'wide', 'ഓട്ടോമേറ്റഡ് ഡാഷ്ബോർഡ് ഉണ്ടെങ്കിൽ മിനിറ്റുകൾക്കുള്ളിൽ എല്ലാം കാണാം.'), ('V', 'V', 'ഡാറ്റ എവിടെ നിന്നാണ് വരുന്നത് എന്നതിനനുസരിച്ചാണ് ഇതിന്റെ നിർമ്മാണം.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായ കണക്കുകൾ ഉണ്ടെങ്കിൽ തീരുമാനം എടുക്കാൻ എളുപ്പമാണ്.')],
 'കൃത്യമായ കണക്ക്\nമികച്ച തീരുമാനം', topics.CTAS['dash'][0], theme='new',
 cap_ml='ഒരു ബിസിനസ് ഉടമ ദിവസവും അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കണക്കുകൾ ഒരു ഡാഷ്ബോർഡിലൂടെ ലളിതമായി കാണാം. നിങ്ങളുടെ ബിസിനസ് രീതി അനുസരിച്ച് ഇത് മാറ്റം വരാം. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Track the most important business metrics daily through a simple dashboard. The features depend on your specific business needs. Comment to know more.',
 cap_mg='Oru business owner daily arinjirikkenda kanakkukal dashboard vazhi munnil ethikkam. Ithu nithyavum nokkunnathu nallathaanu. Kooduthal ariyan DASHBOARD ennu comment cheyyu.')

duo('dbd146', 'restaurant', 'A', 'cafe', 'ഏത് ഐറ്റം കൂടുതൽ\nവിൽക്കുന്നു എന്ന് എങ്ങനെ\nതിരിച്ചറിയാം?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ഏത് വിഭവമാണ് ആളുകൾക്ക് കൂടുതൽ ഇഷ്ടമെന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ആൽവിനേ, വിൽപന വിവരങ്ങൾ വിശകലനം ചെയ്യുന്ന ഒരു ഡാഷ്ബോർഡ് ഉപയോഗിക്കാം.'), ('A', 'A', 'ഇത് നോക്കിയാൽ ലാഭം കൂട്ടാൻ പറ്റുമോ?'), ('V', 'wide', 'കൂടുതൽ വിൽക്കുന്നതും കുറഞ്ഞതും തിരിച്ചറിഞ്ഞാൽ മെനു പരിഷ്കരിക്കാം.'), ('V', 'V', 'പല സമയങ്ങളിലെ വിൽപന രീതികൾ നോക്കി സ്റ്റോക്ക് ക്രമീകരിക്കാനും സാധിക്കും.'), ('A', 'wide', 'ഇത് നല്ലതാണല്ലോ, വെറുതെ സാധനങ്ങൾ വാങ്ങി കളയേണ്ടി വരില്ല.')],
 'വിവേകത്തോടെയുള്ള\nമെനു പ്ലാനിംഗ്', topics.CTAS['dash'][0], theme='crm',
 cap_ml='റസ്റ്റോറന്റിലെ വിൽപന രീതികൾ മനസ്സിലാക്കി മെനുവും സ്റ്റോക്കും ക്രമീകരിക്കാൻ ഡാഷ്ബോർഡുകൾ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ് മെച്ചപ്പെടുത്താൻ ഇത് ഉപകരിക്കും. കൂടുതൽ വിവരങ്ങൾക്കായി മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Understand your restaurant's sales patterns to optimize your menu and stock. Custom dashboards provide deep insights. Message us for details.",
 cap_mg='Restaurant-ile sales patterns manassilakkan dashboard sahayikkum. Food items waste aakathe nokkan ithu nallathaanu. Kooduthal ariyan message cheyyu.')
