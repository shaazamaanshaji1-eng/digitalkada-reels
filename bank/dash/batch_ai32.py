# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd161', 'trader', 'A', 'shop', 'ഡാഷ്ബോർഡ് പ്ലാൻ ചെയ്യുമ്പോൾ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'സുരേഷേ, എന്റെ ഷോപ്പിൽ ഒരു ഡാഷ്ബോർഡ് വേണം, അത് തുടങ്ങുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ ബിസിനസ്സിൽ ദിവസവും കാണേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ലിസ്റ്റ് ചെയ്യുക.'), ('A', 'A', 'നിലവിലുള്ള ബില്ലിംഗ് സിസ്റ്റത്തിൽ നിന്ന് ഡാറ്റ എടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, നിങ്ങളുടെ ഡാറ്റ എവിടെയാണ് സ്റ്റോർ ചെയ്തിരിക്കുന്നത് എന്നതിനനുസരിച്ചാണ് അത് തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ഫോണിൽ വേണോ അതോ വലിയ സ്ക്രീനിൽ വേണോ എന്നതും പ്ലാനിംഗിൽ പ്രധാനമാണ്.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായ പ്ലാൻ ഉണ്ടെങ്കിൽ അനാവശ്യ ചെലവുകൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nവിജയം നൽകും', topics.CTAS['dash'][0], theme='faq',
 cap_ml='ഒരു ഡാഷ്ബോർഡ് നിർമ്മിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ ആവശ്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്യേണ്ടതുണ്ട്. ഡാറ്റ എവിടെ നിന്ന് വരുന്നു എന്നത് ഇതിൽ പ്രധാനമാണ്. പ്ലാൻ ചെയ്യാൻ സഹായം വേണോ?',
 cap_en='Plan your business dashboard requirements before you start. Knowing where your data comes from is key to a successful setup. Need help planning?',
 cap_mg='Oru dashboard nirmathikkum munpu requirements krithyamayi plan cheyanam. Data evide ninnu varunnu ennath pradhanamaanu. Plan cheyyan sahayom veno?')

duo('dbd162', 'owner_abroad', 'A', 'home', 'നാട്ടിലെ ഷോപ്പിലെ വിവരങ്ങൾ\nഗൾഫിലിരുന്ന് കാണണോ?', [('A', 'wide', 'അരുണേ, ദുബായിൽ ഇരിക്കുമ്പോൾ നാട്ടിലെ ഷോപ്പിൽ എന്ത് നടക്കുന്നു എന്ന് അറിയാൻ പ്രയാസമാണ്.'), ('V', 'V', 'സ്നേഹേ, നിങ്ങളുടെ ഷോപ്പിലെ സെയിൽസ് വിവരങ്ങൾ തത്സമയം ഫോണിൽ കാണാൻ ഒരു ഡാഷ്ബോർഡ് ചെയ്യാം.'), ('A', 'A', 'അതിന് വലിയ സെറ്റപ്പ് ഒന്നും വേണ്ടല്ലോ?'), ('V', 'wide', 'ഇല്ല, നിലവിലുള്ള കണക്കുകൾ ഇന്റർനെറ്റ് വഴി കണക്ട് ചെയ്താൽ മതി.'), ('V', 'V', 'സ്റ്റാഫ് എപ്പോഴൊക്കെ ബില്ല് അടിക്കുന്നുണ്ടെന്ന് അപ്പോൾ തന്നെ നിങ്ങൾക്ക് അറിയാൻ പറ്റും.'), ('A', 'wide', 'ഇത് ഗൾഫിലുള്ള എന്റെ സുഹൃത്തിന് വലിയ ഉപകാരമാകും.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇതൊന്ന് അയച്ചു കൊടുക്കൂ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് ഉള്ള പ്രവാസികൾക്ക് ഈ ഡാഷ്ബോർഡ് വലിയ ഉപകാരമാകും. സ്റ്റാഫിനെ വിളിക്കാതെ തന്നെ എല്ലാ വിവരങ്ങളും ഫോണിൽ ലഭിക്കും. ഇത് നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='This dashboard is a game-changer for expats with businesses in Kerala. Get all updates on your phone without calling staff. Send this to your friend in the Gulf.',
 cap_mg='Nattil business ulla pravasikalkku ee dashboard valiya upakaramaakum. Staffine vilikkaathe ellam phone-il ariyam. Ithu ningalude pravasi suhruthinu ayachu kodukkoo.')

