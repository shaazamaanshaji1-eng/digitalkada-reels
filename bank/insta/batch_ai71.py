# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd298', 'shop_owner', 'A', 'shop', 'കമന്റ് ചെയ്യുമ്പോൾ ഡിഎം\nവരുന്ന സിസ്റ്റം എങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർ പോസ്റ്റിന് താഴെ കമന്റ് ചെയ്യുമ്പോൾ ഡിഎം പോകുന്നത് എങ്ങനെയാണ്?'), ('V', 'V', 'ബിനൂ, മെറ്റായുടെ ഒഫീഷ്യൽ എപിഐ വഴിയാണ് ഇത് സുരക്ഷിതമായി ചെയ്യുന്നത്.'), ('A', 'A', 'ഇതിന് അക്കൗണ്ട് പാസ്\u200cവേഡ് കൊടുക്കേണ്ട ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ഔദ്യോഗിക വഴി ഉപയോഗിച്ചാൽ പാസ്\u200cവേഡ് കൊടുക്കേണ്ടി വരില്ല.'), ('V', 'V', 'എന്നാൽ വ്യാജ ബോട്ടുകൾക്ക് പാസ്\u200cവേഡ് നൽകിയാൽ അക്കൗണ്ട് പൂട്ടാം.'), ('A', 'wide', 'എന്നാൽ ശരിയായ രീതി മാത്രം ഉപയോഗിക്കാം.')],
 'ഔദ്യോഗിക സിസ്റ്റം മാത്രം\nഉപയോഗിച്ച് ബിസിനസ്സ് വളർത്തൂ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാമിൽ കമന്റ് ചെയ്യുമ്പോൾ ഓട്ടോമാറ്റിക് ഡിഎം അയക്കാൻ മെറ്റായുടെ ഔദ്യോഗിക വഴി ഉപയോഗിക്കാം. അക്കൗണ്ട് സുരക്ഷിതമായി സൂക്ഷിക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ്സിന് ഇതാണോ ആവശ്യം?',
 cap_en='Learn how official Meta API helps you send automated DMs safely without sharing passwords. Is your account protected?',
 cap_mg='Instagram-il comment cheyyumbol automatic DM ayakkan official vazhi upayogikkam. Ningalude account safe aano?')

duo('igd301', 'shop_owner', 'A', 'shop', 'കമന്റ് ഡിഎം ഉപയോഗിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യം?', [('A', 'wide', 'സുരേഷേ, കമന്റ് ഡിഎം ചെയ്യുമ്പോൾ ഇൻസ്റ്റഗ്രാമിൽ എന്തെങ്കിലും ലിമിറ്റ് ഉണ്ടോ?'), ('V', 'V', 'ബിനൂ, ഉണ്ട്, പോസ്റ്റിന് താഴെ മെസ്സേജ് ചെയ്തവരുമായി ഇരുപത്തിനാല് മണിക്കൂറേ സംസാരിക്കാനാകൂ.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ പിന്നീട് മെസ്സേജ് അയക്കാൻ കഴിയില്ലേ?'), ('V', 'wide', 'പിന്നീട് സിസ്റ്റം വഴി തനിയെ മെസ്സേജ് അയക്കാൻ സാധിക്കില്ല.'), ('V', 'V', 'അതുകൊണ്ട് ആദ്യത്തെ മെസ്സേജിൽ തന്നെ പ്രധാന വിവരങ്ങൾ നൽകണം.'), ('A', 'wide', 'ഈ സമയം കൃത്യമായി ഓർത്തു വെക്കാം.')],
 'പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേറ്റഡ് ഡിഎമ്മുകൾക്ക് 24 മണിക്കൂർ സമയപരിധിയുണ്ട്. നിങ്ങളുടെ ബിസിനസ്സ് പേജ് ഉള്ള കൂട്ടുകാരന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Automated DMs on Instagram work within a 24-hour window. Send this important tip to a friend running a business.',
 cap_mg='Automated DM-ukalkku 24 hour limit undu. Business thudanguna koottukaaranu ithu ayachu kodukkoo.')

