# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd126', 'shop_owner', 'B', 'shop', 'കമന്റ് ചെയ്താൽ ഡിഎം വരുന്നത്\nഎങ്ങനെയാണെന്ന് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ ഷോപ്പിന്റെ പോസ്റ്റിൽ ആരെങ്കിലും കീവേഡ് കമന്റ് ചെയ്താൽ ഉടൻ മെസ്സേജ് പോകുന്നത് കണ്ടു.'), ('V', 'V', 'ബിനൂ, അതിനെ ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ എന്ന് പറയും. മെറ്റയുടെ ഒഫീഷ്യൽ എപിഐ വഴി ഇത് ചെയ്യാം.'), ('A', 'A', 'ഇത് ചെയ്യാൻ ഓരോ തവണയും നമ്മൾ ലോഗിൻ ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'ഒരിക്കലുമില്ല, നിങ്ങൾ സെറ്റ് ചെയ്യുന്ന വാക്ക് ആര് കമന്റ് ചെയ്താലും സിസ്റ്റം അത് തിരിച്ചറിയും.'), ('V', 'V', 'ഉടൻ തന്നെ അവർക്ക് വേണ്ട വിവരങ്ങളോ ലിങ്കോ മെസ്സേജ് ആയി അക്കൗണ്ടിൽ എത്തും.'), ('A', 'wide', 'ഷോപ്പിൽ തിരക്കുള്ളപ്പോൾ കസ്റ്റമർക്ക് മറുപടി നൽകാൻ ഇത് നല്ലതാണല്ലോ.')],
 'കമന്റ് വഴി വിവരങ്ങൾ\nഓട്ടോമാറ്റിക് ആയി നൽകാം', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ വഴി കമന്റുകൾക്ക് ഉടൻ മറുപടി നൽകാം. ബിസിനസ് പേജുകളിൽ ഇത് എങ്ങനെ ഉപകരിക്കും? കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ.',
 cap_en='Learn how Instagram automation can reply to comments instantly. See how this helps business pages grow. Watch the video for details.',
 cap_mg='Instagram automation vazhi commentukalkku udan marupadi nalkam. Business pageukalil ithu engane upakarikkum? Kooduthal ariyan video kanoo.')

duo('igd128', 'clinic', 'B', 'office', 'രാത്രി വരുന്ന മെസ്സേജുകൾക്ക്\nആര് മറുപടി നൽകും?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിലേക്ക് രാത്രി വൈകി ഇൻസ്റ്റഗ്രാമിൽ മെസ്സേജ് വരുന്നുണ്ട്, അപ്പോൾ മറുപടി നൽകാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'നേഹേ, അതിനാണ് ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നത്. മെസ്സേജ് വന്നാൽ അപ്പോൾ തന്നെ റിപ്ലൈ പോകും.'), ('A', 'A', 'അത് കസ്റ്റമർക്ക് ഒരു മോശം അനുഭവം ആകില്ലേ?'), ('V', 'wide', 'ഇല്ല, നമ്മൾ അവരോട് സംസാരിക്കുന്നത് പോലെ തന്നെ ഓട്ടോമാറ്റിക് മറുപടികൾ സെറ്റ് ചെയ്യാം.'), ('V', 'V', 'സർവീസ് വിവരങ്ങളോ ഫോൺ നമ്പറോ ഒക്കെ അവർക്ക് അപ്പോൾ തന്നെ കിട്ടും.'), ('A', 'wide', 'രാത്രി വരുന്ന അന്വേഷണങ്ങൾ ഇനി മിസ്സ് ആകില്ലല്ലോ.')],
 'ഇനി കസ്റ്റമർക്ക്\nകാത്തിരിക്കേണ്ടി വരില്ല', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാമിൽ രാത്രി വരുന്ന മെസ്സേജുകൾക്ക് ഓട്ടോമാറ്റിക് ആയി മറുപടി നൽകാം. കസ്റ്റമർ സർവീസ് മെച്ചപ്പെടുത്താൻ ഇത് സഹായിക്കും. വീഡിയോ കാണൂ.',
 cap_en='Reply to Instagram messages automatically even at night. Improve your customer service easily. Watch the video.',
 cap_mg='Instagramil rathri varunna messageukalkku automatic ayi marupadi nalkam. Customer service mechappeduthan ithu sahayikkum. Video kanoo.')

duo('igd131', 'coach', 'B', 'classroom', 'ഇൻസ്റ്റഗ്രാം ഡിഎം അയക്കുമ്പോൾ\nഈ 24 മണിക്കൂർ ലിമിറ്റ് അറിയാമോ?', [('A', 'wide', 'ആദർശേ, ഓട്ടോമേഷൻ വഴി ആർക്ക് വേണമെങ്കിലും എപ്പോൾ വേണമെങ്കിലും മെസ്സേജ് അയക്കാമോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, കസ്റ്റമർ അവസാനമായി മെസ്സേജ് അയച്ച് 24 മണിക്കൂറിനുള്ളിൽ മാത്രമേ മറുപടി നൽകാവൂ.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ പിന്നീട് മെസ്സേജ് അയക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ലിമിറ്റ് കഴിഞ്ഞാൽ പ്രൊഫഷണൽ അക്കൗണ്ടുകളിൽ നിന്ന് ഓട്ടോമാറ്റിക് മെസ്സേജുകൾ പോകില്ല.'), ('V', 'V', 'സ്പാം ഒഴിവാക്കാൻ ഇൻസ്റ്റഗ്രാം വെച്ചിട്ടുള്ള നിബന്ധനയാണിത്.'), ('A', 'wide', 'അപ്പോൾ കൃത്യസമയത്ത് തന്നെ മറുപടി നൽകാൻ ശ്രദ്ധിക്കണം അല്ലേ.')],
 'നിശ്ചിത സമയത്തിനുള്ളിൽ\nമറുപടി നൽകണം', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം ഓട്ടോമേഷനിലെ 24 മണിക്കൂർ ലിമിറ്റിനെ കുറിച്ച് അറിയാമോ? സ്പാം ഒഴിവാക്കാൻ ഇത് ശ്രദ്ധിക്കുക. വീഡിയോ കാണൂ.',
 cap_en='Do you know about the 24-hour limit in Instagram DM automation? Avoid spamming with this tip. Watch the video.',
 cap_mg='Instagram DM automationile 24 hour limitine kurichu ariyamon? Spam ozhivakkan ithu shradhikkuka. Video kanoo.')

duo('igt132', 'shop_owner', 'B', 'teashop', '3 കാര്യം: ഇൻസ്റ്റഗ്രാം\nഓട്ടോമേഷൻ തുടങ്ങും മുൻപ്', [('A', 'wide', 'വിഷ്ണൂ, ഷോപ്പിന്റെ പേജിൽ ഓട്ടോമേഷൻ തുടങ്ങണം എന്നുണ്ട്, എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, ആദ്യം നിങ്ങളുടെ അക്കൗണ്ട് ഒരു പ്രൊഫഷണൽ ബിസിനസ് അക്കൗണ്ട് ആണെന്ന് ഉറപ്പുവരുത്തുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഫേസ്ബുക്ക് പേജുമായി നിങ്ങളുടെ ഇൻസ്റ്റഗ്രാം അക്കൗണ്ട് ലിങ്ക് ചെയ്തിരിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, മെറ്റയുടെ അംഗീകാരമുള്ള ടൂളുകൾ മാത്രമേ കണക്ട് ചെയ്യാവൂ.'), ('A', 'wide', 'പുതിയതായി കട തുടങ്ങുന്ന എന്റെ സുഹൃത്തിന് ഇത് ഉപകാരപ്പെടും.')],
 'പുതിയതായി കട തുടങ്ങുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['insta'][0], theme='tip',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these 3 things in mind before starting Instagram automation. Send this video to a friend starting a new shop.',
 cap_mg='Instagram automation thudangan agrahikkunnavar ee 3 karyangal shradhikkuka. Puthiya kada thudangunna suhruthinu ee video ayachu kodukkoo.')

