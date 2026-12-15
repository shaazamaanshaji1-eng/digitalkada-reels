# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd051', 'owner_abroad', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിന്റെ\nസെയിൽസ് എങ്ങനെ കാണാം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിലെ ഓരോ ദിവസത്തെയും സെയിൽസ് കൃത്യമായി കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, ഒരു കസ്റ്റം ഡാഷ്ബോർഡ് ഉണ്ടെങ്കിൽ ഫോണിൽ തന്നെ എല്ലാ വിവരങ്ങളും കാണാം.'), ('A', 'A', 'അതിന് ഷോപ്പിലെ കമ്പ്യൂട്ടർ തന്നെ എപ്പോഴും നോക്കിയിരിക്കേണ്ടി വരില്ലേ?'), ('V', 'wide', 'വേണ്ട, ബില്ലിംഗ് സോഫ്റ്റ് വെയറിൽ നിന്നുള്ള വിവരങ്ങൾ ഓട്ടോമാറ്റിക് ആയി ഇതിലേക്ക് എത്തും.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും മൊത്തം കച്ചവടവും സ്റ്റോക്കും ഒക്കെ ഒരൊറ്റ സ്ക്രീനിൽ തെളിയും.'), ('A', 'wide', 'എങ്കിൽ നാട്ടിലെ സ്റ്റാഫിനോട് ഓരോ തവണയും കണക്ക് ചോദിക്കേണ്ടി വരില്ലല്ലോ.')],
 'ദൂരത്തിരുന്നും ബിസിനസ്\nനിയന്ത്രിക്കാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ഷോപ്പുള്ള പ്രവാസികൾക്ക് ഈ ഡാഷ്ബോർഡ് വഴി എവിടെയിരുന്നും കാര്യങ്ങൾ നിയന്ത്രിക്കാം. സെയിൽസ് വിവരങ്ങൾ വിരൽത്തുമ്പിൽ എത്തും. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Business owners living abroad can now track their Kerala shop sales in real-time using custom dashboards. Access all data on your phone. DM for details.',
 cap_mg='Nattile shopile sales kkanan ippo prathykam software dashboard upayogikkam. Mobileil thanne ellam kanam. Kooduthal ariyan message cheyyu.')

duo('dbd054', 'restaurant', 'A', 'cafe', 'കൂടുതൽ വിൽക്കുന്ന വിഭവം\nഎങ്ങനെ തിരിച്ചറിയാം?', [('A', 'wide', 'റോഷാ, എന്റെ റെസ്റ്റോറന്റിൽ ഏത് ഫുഡ് ആണ് ആളുകൾക്ക് കൂടുതൽ ഇഷ്ടമെന്ന് കൃത്യമായി അറിയണം.'), ('V', 'V', "ആൽവിനേ, നിങ്ങളുടെ സെയിൽസ് ഡാറ്റ വിശകലനം ചെയ്താൽ 'മോസ്റ്റ് സെല്ലിംഗ് ഐറ്റംസ്' ലിസ്റ്റ് കിട്ടും."), ('A', 'A', 'അത് നോക്കി മെനുവിൽ മാറ്റം വരുത്താൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഡിമാൻഡ് കുറഞ്ഞ വിഭവങ്ങൾ ഒഴിവാക്കി ലാഭം കൂട്ടാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'സമയത്തിനനുസരിച്ച് ഓർഡറുകൾ മാറുന്നത് നോക്കി സ്റ്റോക്ക് നേരത്തെ കരുതാവുന്നതാണ്.'), ('A', 'wide', 'ഇത് റെസ്റ്റോറന്റ് ബിസിനസിൽ വലിയൊരു മാറ്റം തന്നെ കൊണ്ടുവരും.')],
 'ഡാറ്റ നോക്കി\nമെനു മാറ്റാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിലെ വിൽപന ഡാറ്റ നോക്കി ഏറ്റവും ലാഭകരമായ വിഭവങ്ങൾ ഏതൊക്കെയെന്ന് കണ്ടെത്താം. ബിസിനസ് പ്ലാനിംഗ് ഇനി എളുപ്പം. ഈ വീഡിയോ സേവ് ചെയ്യൂ.',
 cap_en='Identify your best-selling restaurant dishes using sales data dashboards. Optimize your menu for better profits. Save this for later.',
 cap_mg='Restaurantile sales data nokki best selling items ethokkeyennu thirichariyan dashboard sahayikkum. Menu planning ippo smart akkoo.')

duo('dbd057', 'trader', 'A', 'shop', 'സ്റ്റോക്ക് തീരുമെന്ന് പേടിയാണോ?\nഇതൊന്ന് പരീക്ഷിക്കൂ', [('A', 'wide', 'സുരേഷേ, ചില സാധനങ്ങൾ തീരുന്നത് ലാസ്റ്റ് മിനിറ്റിലാണ് അറിയുന്നത്, കസ്റ്റമർ വരുമ്പോൾ സ്റ്റോക്കില്ലാത്ത അവസ്ഥ.'), ('V', 'V', 'ബിനൂ, സ്റ്റോക്ക് ഒരു നിശ്ചിത അളവിൽ കുറയുമ്പോൾ ഡാഷ്ബോർഡിൽ വാർണിംഗ് കാണിക്കാൻ പറ്റും.'), ('A', 'A', 'അപ്പോൾ തീരുന്നതിന് മുൻപേ എനിക്ക് ഓർഡർ ചെയ്യാൻ പറ്റുമല്ലേ?'), ('V', 'wide', 'അതെ, ഓരോ ഐറ്റവും എത്രത്തോളം ഉണ്ടെന്ന് എപ്പോഴും ലൈവ് ആയി കാണാൻ സാധിക്കും.'), ('V', 'V', 'ഇത് വഴി അനാവശ്യമായി സാധനങ്ങൾ വാരിക്കൂട്ടുന്നത് ഒഴിവാക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'എങ്കിൽ ബിസിനസിലെ നഷ്ടം കുറയ്ക്കാൻ ഇത് ഒരുപാട് സഹായിക്കും.')],
 'സ്റ്റോക്ക് കൃത്യമാക്കാം\nനഷ്ടം ഒഴിവാക്കാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='സ്റ്റോക്ക് തീരുന്നത് മുൻകൂട്ടി അറിയാൻ ഡിജിറ്റൽ ഡാഷ്ബോർഡ് ഉപയോഗിക്കാം. ബിസിനസ്സിലെ വലിയൊരു തലവേദന ഇതിലൂടെ ഒഴിവാക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Avoid out-of-stock situations with real-time stock monitoring dashboards. Manage your inventory smarter. Message us for more info.',
 cap_mg='Stock theernu pokunnathu munnkootty ariyan dashboard sahayikkum. Inventory management ippo eluppamakkoo. Ariyan message cheyyu.')

