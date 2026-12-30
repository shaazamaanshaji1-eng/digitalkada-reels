# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd306', 'shop_owner', 'B', 'shop', 'കമന്റ് ചെയ്യുമ്പോൾ\nതനിയെ ഡിഎം പോകുമോ?', [('A', 'wide', 'സുരേഷേ, ഇൻസ്റ്റഗ്രാമിൽ പ്രോഡക്റ്റ് പോസ്റ്റിന് താഴെ കമന്റ് ചെയ്യുന്നവർക്ക് മെസ്സേജ് അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, മെറ്റയുടെ ഒഫീഷ്യൽ എപിഐ വഴി അത് സുരക്ഷിതമായി ചെയ്യാം.'), ('A', 'A', 'നമ്മൾ നേരിട്ട് പോയി മറുപടി കൊടുക്കേണ്ടി വരില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഉപഭോക്താക്കൾ പ്രത്യേക കീവേഡ് കമന്റ് ചെയ്യുമ്പോൾ സിസ്റ്റം തനിയെ ഡിഎം നൽകും.'), ('V', 'V', 'പക്ഷേ അവർ ആദ്യം കമന്റോ മെസ്സേജോ അയച്ചാൽ മാത്രമേ ഇത് പ്രവർത്തിക്കൂ.'), ('A', 'wide', 'എന്നാൽ അത് ഷോപ്പിലേക്ക് വളരെ ഉപകാരപ്പെടും.')],
 'ഔദ്യോഗിക രീതി മാത്രം\nഡിഎമ്മിനായി ഉപയോഗിക്കൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം വഴി ഉപഭോക്താക്കൾക്ക് തനിയെ മെസ്സേജ് അയക്കാൻ ഒഫീഷ്യൽ എപിഐ സഹായിക്കും. നിയമാനുസൃതമായ രീതിയിൽ ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് മനസിലാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how official Meta API helps send automated DMs when customers comment on your Instagram posts. Do you use Instagram automation for your business?',
 cap_mg='Instagram vazhi customersinu thaniye message ayakkan official API sahaayikkum. Niyamaanusarithamaaya reethiyil ithu engane pravarthikkunnu ennu manassilaakkoo. Kooduthal vivarangalrkkayi thazhe comment cheyyoo.')

duo('igd309', 'coach', 'B', 'classroom', 'റീൽ ഇടാൻ സമയമില്ലെങ്കിൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'ആദർശേ, എല്ലാ ദിവസവും ക്ലാസ്സ് പോസ്റ്റുകളും റീലുകളും ഇടാൻ സമയം കിട്ടുന്നില്ല.'), ('V', 'V', 'നിമ്മീ, ഇൻസ്റ്റഗ്രാം ഒഫീഷ്യൽ എപിഐ വഴി കണ്ടന്റുകൾ മുൻകൂട്ടി ഷെഡ്യൂൾ ചെയ്യാം.'), ('A', 'A', 'അത് പേജിന്റെ റീച്ചിനെ ബാധിക്കുമോ?'), ('V', 'wide', 'ഇല്ല, ഒഫീഷ്യൽ രീതിയായതുകൊണ്ട് സുരക്ഷിതമായി പോസ്റ്റുകൾ പബ്ലിഷ് ചെയ്യപ്പെടും.'), ('V', 'V', 'വർക്ക് ലോഡ് കുറയ്ക്കാനും കൃത്യത പാലിക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇനി സമയം ലാഭിച്ച് കോച്ചിംഗിൽ ശ്രദ്ധിക്കാം.')],
 'കൃത്യമായ പോസ്റ്റിംഗ്\nസമയം ലാഭിക്കാം', topics.CTAS['insta'][0], theme='new',
 cap_ml='ദിവസവും പോസ്റ്റുകൾ ഇടാൻ സമയം ലഭിക്കുന്നില്ലേ? ഇൻസ്റ്റഗ്രാം ഒഫീഷ്യൽ സിസ്റ്റം വഴി മുൻകൂട്ടി കണ്ടന്റുകൾ പോസ്റ്റ് ചെയ്യാം. പേജിന്റെ വളർച്ച വേഗത്തിലാക്കൂ. കൂടുതൽ അറിയാൻ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en='Schedule your reels and posts using official Instagram API tools to maintain consistency. Save time and grow your professional page. Do you schedule your posts?',
 cap_mg='Divasavum postukal idaan samayam labhikkunnille? Instagram official system vazhi munkootty contentukal post cheyyam. Njangalute page follow cheyyoo.')

duo('igd311', 'shop_owner', 'A', 'canteen', 'ഡിഎം ഓട്ടോമേഷനിൽ\n24 മണിക്കൂർ ലിമിറ്റോ?', [('A', 'wide', 'അമലേ, ഇൻസ്റ്റഗ്രാമിൽ ഓട്ടോമാറ്റിക് ഡിഎം അയക്കുന്നതിന് സമയപരിധി ഉണ്ടോ?'), ('V', 'V', 'ആതിരേ, ഉണ്ട്, ഉപഭോക്താവ് അവസാനം അയച്ച മെസ്സേജിന് ശേഷം 24 മണിക്കൂർ വരെ മാത്രം.'), ('A', 'A', 'അതിന് ശേഷം മെസ്സേജ് അയക്കാൻ കഴിയില്ലേ?'), ('V', 'wide', 'ഇല്ല, സ്പാം ഒഴിവാക്കാൻ മെറ്റ നൽകിയിരിക്കുന്ന സുരക്ഷാ മാനദണ്ഡമാണിത്.'), ('V', 'V', 'അതുകൊണ്ട് ആദ്യ മെസ്സേജിൽ തന്നെ പ്രധാന വിവരങ്ങൾ നൽകണം.'), ('A', 'wide', 'ഈ സമയപരിധി മനസ്സിൽ വെച്ച് ഡിഎം ക്രമീകരിക്കാം.')],
 '24 മണിക്കൂർ ലിമിറ്റ്\nകൃത്യമായി അറിയുക', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേറ്റഡ് ഡിഎമ്മുകൾക്ക് 24 മണിക്കൂർ സമയപരിധിയുണ്ട്. സന്ദേശങ്ങൾ സ്പാം ആകാതിരിക്കാൻ ഈ രീതി സഹായിക്കുന്നു. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="Automated DMs on Instagram are limited to a 24-hour window from the user's last message. Plan your responses efficiently. Follow us for more tech awareness.",
 cap_mg='Instagram automated DMukalkku 24 manikkoor samayaparidhiyundu. Sandheshangal spam aakaathirikkaan ithu sahaayikkum. Njangalute page follow cheyyoo.')
