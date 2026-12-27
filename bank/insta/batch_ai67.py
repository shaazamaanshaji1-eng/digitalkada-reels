# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd275', 'shop_owner', 'B', 'shop', 'കമന്റ് ചെയ്താൽ ഡിഎം വരുന്നത് എങ്ങനെ?\nമെറ്റാ എപിഐ ഉപയോഗിക്കാമോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ ഷോപ്പിലെ പോസ്റ്റിന് താഴെ കീവേഡ് കമന്റ് ചെയ്താൽ ഡിഎം പോകുന്നത് എങ്ങനെയാ?'), ('V', 'V', 'ബിനൂ, അതിന് മെറ്റയുടെ ഒഫീഷ്യൽ എപിഐ ഉപയോഗിച്ച് ഓട്ടോമേഷൻ സെറ്റ് ചെയ്യണം.'), ('A', 'A', 'അത് ഉപയോഗിക്കുന്നത് കൊണ്ട് പേജിന് പ്രശ്നം ഒന്നും ഉണ്ടാവില്ലല്ലോ?'), ('V', 'wide', 'ഇല്ല, ഇത് മെറ്റയുടെ തന്നെ സംവിധാനമാണ്. തേർഡ് പാർട്ടി ആപ്പുകൾ പോലെ അപകടമല്ല.'), ('V', 'V', 'പ്രൊഫഷണൽ അക്കൗണ്ട് ഉണ്ടെങ്കിൽ നമുക്ക് ഇത് സുരക്ഷിതമായി സെറ്റ് ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ ഇത് ട്രൈ ചെയ്യണം, മാനുവൽ ആയി അയക്കാൻ നല്ല ബുദ്ധിമുട്ടാണ്.')],
 'മെറ്റാ എപിഐ വഴി\nസുരക്ഷിതമായി ഓട്ടോമേറ്റ് ചെയ്യാം', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ബിസിനസ് പേജുകളിൽ ഓട്ടോമാറ്റിക് ഡിഎം അയക്കാൻ മെറ്റയുടെ തന്നെ സംവിധാനങ്ങൾ ലഭ്യമാണ്. ഇത് എങ്ങനെ സുരക്ഷിതമായി ചെയ്യാം എന്ന് നോക്കാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Learn how to use Meta's official API for Instagram automation. It's safe and efficient for business owners. Message us to know more.",
 cap_mg='Instagram business page-il automatic DM ayakkan Meta official API upayogikkam. Ithine kurichu kooduthal ariyan message cheyyoo.')

duo('igd277', 'restaurant', 'B', 'cafe', 'രാത്രി വന്ന ഡിഎം-ന് ആര് മറുപടി നൽകും?\nകസ്റ്റമർ വെയിറ്റ് ചെയ്യണോ?', [('A', 'wide', 'റോഷാ, നമ്മുടെ റെസ്റ്റോറന്റിലേക്ക് രാത്രി വൈകി ഡിഎം വരുന്നുണ്ട്, ആരും മറുപടി കൊടുക്കാറില്ല.'), ('V', 'V', 'ആൽവിനേ, അതിന് ഓട്ടോമേഷൻ സെറ്റ് ചെയ്താൽ മതി, ആ സമയം തന്നെ റിപ്ലൈ പോകും.'), ('A', 'A', 'പക്ഷെ എല്ലാ സമയത്തും മെസ്സേജ് അയക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'കസ്റ്റമർ മെസ്സേജ് അയച്ചാൽ 24 മണിക്കൂർ വരെ നമുക്ക് ഓട്ടോമാറ്റിക് മറുപടി നൽകാം.'), ('V', 'V', 'ഇത് വഴി രാത്രി വരുന്ന അന്വേഷണങ്ങളും നമുക്ക് പെട്ടെന്ന് അറ്റൻഡ് ചെയ്യാം.'), ('A', 'wide', 'അത് നല്ലതാണ്, കസ്റ്റമർക്ക് ഉടനെ മറുപടി കിട്ടുമല്ലോ.')],
 'രാത്രിയും കസ്റ്റമർക്ക്\nമറുപടി നൽകാം', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ബിസിനസ് പേജുകളിലേക്ക് രാത്രി വരുന്ന മെസ്സേജുകൾക്ക് ഉടൻ മറുപടി നൽകാൻ ഓട്ടോമേഷൻ സഹായിക്കും. 24 മണിക്കൂർ വിൻഡോ എങ്ങനെ ഉപയോഗിക്കാം? ചോദിക്കൂ.',
 cap_en='Automate your Instagram DMs to reply to customers even at night. Learn about the 24-hour response window. Ask us how.',
 cap_mg='Business page-ile rathri varunna message-ukalkku reply kodukkan automation sahayikkum. 24 hour window engane upayogikkam? Chodhikkoo.')

duo('igd279', 'shop_owner', 'B', 'gulfoffice', 'നാട്ടിലെ ഷോപ്പിനായി ഗൾഫിൽ നിന്ന്\nഡിഎം അയക്കാമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ എന്റെ ഷോപ്പിലേക്ക് വരുന്ന മെസ്സേജുകൾക്ക് ഗൾഫിലിരുന്ന് എനിക്ക് മറുപടി നൽകാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ഷഹാനേ, അതിന് ഓട്ടോമേഷൻ സിസ്റ്റം നാട്ടിലെ സിസ്റ്റവുമായി കണക്ട് ചെയ്താൽ മതി.'), ('A', 'A', 'അവിടെ മെസ്സേജ് വരുമ്പോൾ ഇവിടെ എനിക്ക് അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'അതെ, എല്ലാ അന്വേഷണങ്ങളും ഒരു ഡാഷ്ബോർഡിൽ കാണാൻ സാധിക്കും.'), ('V', 'V', 'ഷോപ്പ് എവിടെയാണെങ്കിലും നിങ്ങൾക്ക് ലോകത്തിന്റെ എവിടെ നിന്നും മറുപടി നൽകാം.'), ('A', 'wide', 'ഇത് ഷോപ്പ് തുടങ്ങുന്ന എന്റെ സുഹൃത്തിന് പറഞ്ഞു കൊടുക്കണം.')],
 'ഈ വിവരം ഷോപ്പ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ലോകത്തിന്റെ എവിടെയാണെങ്കിലും ഇൻസ്റ്റഗ്രാം അന്വേഷണങ്ങൾക്ക് മറുപടി നൽകാൻ എളുപ്പവഴിയുണ്ട്. ഈ വീഡിയോ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Manage your Kerala business enquiries from anywhere in the world. Share this useful tip with a friend starting a new shop.',
 cap_mg='Nattile business enquiries evidunnum manage cheyyam. Ee video puthiya shop thudangunna suhruthinu ayachu kodukkoo.')
