# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd176', 'shop_owner', 'B', 'shop', 'കമന്റ് വഴി ഡിഎം\nതനിയെ അയക്കാൻ പറ്റുമോ?', [('A', 'wide', 'സുരേഷേ, റീൽസിന് താഴെ ഒരാൾ കമന്റ് ചെയ്താൽ അവർക്ക് തനിയെ മെസ്സേജ് അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും. കീവേഡ് സെറ്റ് ചെയ്താൽ സിസ്റ്റം തനിയെ ലിങ്ക് ഡിഎം ചെയ്യും.'), ('A', 'A', 'ഇതിനെയാണോ കമന്റ് ഓട്ടോമേഷൻ എന്ന് പറയുന്നത്?'), ('V', 'wide', 'അതെ. ഷോപ്പിലേക്ക് വരുന്ന അന്വേഷണങ്ങൾ പെട്ടെന്ന് കൈകാര്യം ചെയ്യാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'മെറ്റയുടെ ഒഫീഷ്യൽ എപിഐ വഴിയാണ് ഇത് പ്രവർത്തിക്കുന്നത്.'), ('A', 'wide', 'ഇത് സെറ്റ് ചെയ്താൽ കസ്റ്റമർക്ക് പെട്ടെന്ന് മറുപടി കിട്ടുമല്ലോ.')],
 'കസ്റ്റമർക്ക് വേഗത്തിൽ\nമറുപടി നൽകാം', topics.CTAS['insta'][0], theme='faq',
 cap_ml='കമന്റ് ചെയ്യുന്നവർക്ക് തനിയെ ഡിഎം അയക്കുന്ന രീതിയെക്കുറിച്ച് അറിയാമോ? ബിസിനസ്സ് ഉടമകൾക്ക് സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും. ഈ ഫീച്ചർ എങ്ങനെ സെറ്റ് ചെയ്യാം എന്ന് നോക്കാം.',
 cap_en="Did you know you can automate DMs for comments? A great way for business owners to save time. Let's see how to set this up.",
 cap_mg='Comment cheyyunnavarkku thaniye DM ayakkunna reethiye kurichu ariyamon? Business ownersnu samayam labhikkan ithu sahayikkum.')

duo('igd177', 'coach', 'A', 'classroom', 'ഡൊമെയ്ൻ സ്വന്തം ഇമെയിലിൽ\nവാങ്ങാൻ ശ്രദ്ധിക്കണോ?', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ ഡൊമെയ്ൻ പേര് ആരുടെ ഇമെയിലിൽ ആയിരിക്കണം?'), ('V', 'V', 'നിമ്മീ, എപ്പോഴും നിങ്ങളുടെ സ്വന്തം ഇമെയിൽ ഐഡിയിൽ തന്നെ ഡൊമെയ്ൻ വാങ്ങുക.'), ('A', 'A', 'ഡെവലപ്പർ വാങ്ങി തരുന്നതിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'wide', 'ഭാവിയിൽ ഡൊമെയ്ൻ പുതുക്കാനോ മാറ്റാനോ നിങ്ങളുടെ നിയന്ത്രണം ആവശ്യമാണ്.'), ('V', 'V', 'മറ്റൊരാളുടെ ഇമെയിലിൽ ആണെങ്കിൽ നിങ്ങൾക്ക് അതിന്റെ പൂർണ്ണ അവകാശം ലഭിക്കില്ല.'), ('A', 'wide', 'ശരിയാണ്, നമ്മുടെ ബിസിനസ് പേര് നമ്മുടെ നിയന്ത്രണത്തിൽ തന്നെ വേണം.')],
 'ഡൊമെയ്ൻ നിയന്ത്രണം\nനിങ്ങളുടെ കൈയ്യിൽ വെക്കുക', topics.CTAS['insta'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുന്നവർ തീർച്ചയായും ശ്രദ്ധിക്കേണ്ട കാര്യം. ഡൊമെയ്ൻ പേര് എപ്പോഴും നിങ്ങളുടെ സ്വന്തം ഇമെയിൽ ഐഡിയിൽ തന്നെ വാങ്ങുക. ഇല്ലെങ്കിൽ ഭാവിയിൽ ബുദ്ധിമുട്ട് നേരിടാം.',
 cap_en='A must-know tip for anyone starting a website. Always buy your domain name using your own email address to maintain full control.',
 cap_mg='Website thudangunnavar sradhikkuka. Domain eppozhum swantham email id-yil thanne vanguka. Illenkil bhaviyil budhimuttu neridam.')

