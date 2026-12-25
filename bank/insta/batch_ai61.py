# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd247', 'shop_owner', 'A', 'shop', 'കമന്റ് ചെയ്താൽ തനിയെ ഡിഎം അയക്കുന്നത്\nസുരക്ഷിതമാണോ?', [('A', 'wide', 'സുരേഷേ, മെറ്റയുടെ ഒഫീഷ്യൽ എപിഐ വഴി കമന്റുകൾക്ക് ഡിഎം അയക്കുന്നത് നിയമപരമാണോ?'), ('V', 'V', 'ബിനൂ, അതെ, ഇൻസ്റ്റഗ്രാം തന്നെ നൽകുന്ന ഒഫീഷ്യൽ എപിഐ ഉപയോഗിച്ചാൽ ഇത് സുരക്ഷിതമാണ്.'), ('A', 'A', 'പക്ഷേ അക്കൗണ്ട് പൂട്ടുമെന്ന് ചിലർ പറയുന്നത് കേട്ടല്ലോ?'), ('V', 'wide', 'അത് വ്യാജ ബോട്ടുകൾ ഉപയോഗിക്കുമ്പോഴാണ്, ഒഫീഷ്യൽ സിസ്റ്റത്തിൽ ആ പേടി വേണ്ട.'), ('V', 'V', 'ഇൻസ്റ്റഗ്രാം നിയമങ്ങൾ പാലിച്ച് ചെയ്യുന്നതുകൊണ്ട് ബിസിനസ് പേജുകൾക്ക് ഇത് ഗുണകരമാണ്.'), ('A', 'wide', 'അപ്പോൾ ശരിയായ രീതി ഏതാണെന്ന് നോക്കി ചെയ്യണം അല്ലേ?')],
 'ഒഫീഷ്യൽ സിസ്റ്റം മാത്രം\nതിരഞ്ഞെടുക്കുക', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ നിയമപരമാണോ? ഒഫീഷ്യൽ എപിഐ ഉപയോഗിക്കുന്നതിനെക്കുറിച്ച് അറിയൂ. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Is Instagram automation legal? Learn about the official API for business. Comment below for more details.',
 cap_mg='Instagram automation legal aano? Official API upayogikkunnathine kurichu ariyu. Kooduthal vivarangalkku comment cheyyu.')

duo('igd250', 'restaurant', 'B', 'teashop', 'എല്ലാ ദിവസവും റീൽ ഇടാൻ\nസമയം കിട്ടുന്നില്ലേ?', [('A', 'wide', 'വിഷ്ണൂ, റസ്റ്റോറന്റിലെ തിരക്ക് കാരണം ഓരോ ദിവസവും വീഡിയോകൾ പോസ്റ്റ് ചെയ്യാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'അനൂ, അതിന് എല്ലാ ദിവസവും ഫോൺ എടുക്കണമെന്നില്ല, കണ്ടന്റുകൾ നേരത്തെ പ്ലാൻ ചെയ്യാം.'), ('A', 'A', 'പക്ഷേ അത് അപ്\u200cലോഡ് ചെയ്യാൻ സമയം വേണ്ടേ?'), ('V', 'wide', 'മെറ്റാ ബിസിനസ് സ്യൂട്ട് വഴി റീലുകൾ നേരത്തെ ഷെഡ്യൂൾ ചെയ്ത് വെക്കാൻ സാധിക്കും.'), ('V', 'V', 'നിങ്ങൾ തിരക്കിലായാലും സിസ്റ്റം കൃത്യസമയത്ത് വീഡിയോകൾ പബ്ലിഷ് ചെയ്തോളും.'), ('A', 'wide', 'ഇത് വലിയ ഉപകാരമാണ്, ഇനി ഒരു മാസത്തെ കണ്ടന്റ് ഒരുമിച്ച് പ്ലാൻ ചെയ്യാം.')],
 'ഷെഡ്യൂളിംഗ് വഴി\nസമയം ലാഭിക്കാം', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ബിസിനസ് തിരക്കിനിടയിൽ റീലുകൾ ഇടാൻ മറന്നുപോകുന്നുണ്ടോ? ഷെഡ്യൂളിംഗ് പരീക്ഷിക്കൂ. ഈ വീഡിയോ ആവശ്യമുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Too busy to post reels daily? Try scheduling your content. Send this to someone who needs to see this.',
 cap_mg='Business thirakkinidayil reels idaan marannu pokundo? Scheduling pareekshikkoo. Ee video aavashyamullavarkku ayachu kodukkoo.')

duo('igd252', 'service_business', 'B', 'office', 'വെബ്സൈറ്റ് ഡൊമൈൻ\nആരുടെ പേരിൽ ആയിരിക്കണം?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ബിസിനസ് വെബ്സൈറ്റിന്റെ ഡൊമൈൻ ഡെവലപ്പർ അദ്ദേഹത്തിന്റെ ഇമെയിലിൽ എടുത്തു.'), ('V', 'V', 'നേഹേ, അത് ശ്രദ്ധിക്കണം, ഡൊമൈനും ഹോസ്റ്റിംഗും എപ്പോഴും നിങ്ങളുടെ സ്വന്തം ഇമെയിലിൽ ആയിരിക്കണം.'), ('A', 'A', 'അതിൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'ഭാവിയിൽ ഡെവലപ്പറെ മാറ്റണമെങ്കിൽ കൺട്രോൾ നിങ്ങളുടെ കയ്യിൽ ഉണ്ടാകില്ല.'), ('V', 'V', 'ബിസിനസ് ഉടമയുടെ പേരിൽ തന്നെ ഈ ആക്സസ് ഉണ്ടെന്ന് ഉറപ്പുവരുത്തണം.'), ('A', 'wide', 'ഇപ്പൊ തന്നെ അത് മാറ്റാൻ ഞാൻ ആവശ്യപ്പെടാം.')],
 'ഡൊമൈൻ കൺട്രോൾ\nനിങ്ങളുടെ കയ്യിൽ വെക്കൂ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഡൊമൈൻ ആക്സസ് ആരുടെ കയ്യിലാണെന്ന് ഉറപ്പുവരുത്താറുണ്ടോ? ഈ കാര്യം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is your website domain in your control? Make sure you own your digital assets. Send this to a friend starting a shop.',
 cap_mg='Website thudangumpol domain access aayude kayyil aanennu urappu varuthaarundo? Ee kaaryam ningalude suhruthinu ayachu kodukkoo.')

