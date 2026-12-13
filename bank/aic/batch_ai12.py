# aic: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd048', 'shop_owner', 'A', 'shop', 'എഐ കണ്ടന്റിലെ പിശക് ഏതാണ്?', [('A', 'wide', 'സുരേഷേ, എഐ ഇട്ട് വിട്ടാൽ പോസ്റ്റുകൾ ഒന്നോണം.'), ('V', 'V', 'ബിനൂ, എന്താ? എങ്ങനെ?'), ('A', 'A', 'റൂൾസ് ഇല്ലാത്തപ്പോൾ ആവർത്തിക്കും.'), ('V', 'wide', 'ശരിയായ ഗൈഡ് ലൈൻ വേണം.')],
 'റൂൾസ് ഇല്ലാത്ത ഓട്ടോമേഷൻ\nപിഴവാണ്.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='ബിസിനസ് പേജിന് എഐ കണ്ടന്റ് ആവശ്യമാണോ? റൂൾസ് ഇല്ലാതെ വിട്ടാൽ പിഴവ് സംഭവിക്കും. നിങ്ങളുടെ പേജ് സുരക്ഷിതമാണോ?',
 cap_en='Does your business page need AI content? Without rules, it makes mistakes. Is your page safe?',
 cap_mg='Biz page-kku AI content avashyamano? Rules illathe vittil pizzav sambhikkum. Ningalude page surakshitamo?')

duo('acd049', 'busy_owner', 'A', 'office', 'എഐ പോസ്റ്റുകൾ ഏതു മുൻകൂട്ടി?', [('A', 'wide', 'രാഹുലേ, എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ സമയം ഇല്ല.'), ('V', 'V', 'നേഹേ, എന്താ? എങ്ങനെ ചെയ്യും?'), ('A', 'A', 'ഷെഡ്യൂൾ ചെയ്തു വെക്കുന്ന സിസ്റ്റം വേണം.'), ('V', 'wide', 'സമയം എളുപ്പമാക്കുന്നു.')],
 'ഷെഡ്യൂൾ ചെയ്തുള്ള പോസ്റ്റ്\nസമയം ലാഭിക്കും.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ബിസിനസ് ഉടമയ്ക്ക് സമയം മതിയാകുമോ? എഐ കൊണ്ട് പോസ്റ്റുകൾ മുൻകൂട്ടി സെറ്റ് ചെയ്യാം. നിങ്ങൾ എപ്പോൾ പോസ്റ്റ് ചെയ്യുന്നു?',
 cap_en='Does a business owner have enough time? Use AI to schedule posts in advance. When do you post?',
 cap_mg='Biz owner-kku samayam matiyakumo? AI kond postukalu bunkutti set cheyyaam. Nimgal eppol post cheyyungo?')

duo('acd050', 'creator_business', 'A', 'cafe', 'എഐ കണ്ടന്റിൽ ചോദ്യം ചോദിക്കേണ്ടേ?', [('A', 'wide', 'റോഷാ, എഐ എഴുതിയത് വായിച്ച് വിടരുത്.'), ('V', 'V', 'ആൽവിനേ, എന്താ? എന്തുകൊണ്ട്?'), ('A', 'A', 'ശരിയായ റൂൾസ് കൊടുക്കണം.'), ('V', 'wide', 'തുടർച്ചയുള്ള ഗുണനിലവാരം വേണം.')],
 'റൂൾസ് കൂടിയാൽ മാത്രം\nശരിയായ കണ്ടന്റ്.', topics.CTAS['aic'][0], theme='new',
 cap_ml='ബിസിനസ് കണ്ടന്റ് തയ്യാറാക്കുമ്പോൾ എഐ മാത്രം മതിയാകുമോ? റൂൾസ് വേണം. നിങ്ങളുടെ കണ്ടന്റ് സ്റ്റ്രാറ്റജി എങ്ങനെയിരിക്കുന്നു?',
 cap_en='Is AI enough for business content? Rules are needed. How is your content strategy?',
 cap_mg='Biz content thayaraakkumbol AI matram matiyakumo? Rules venam. Ningalude content strategy enganeyirikunnu?')

duo('acd051', 'agency', 'A', 'office', 'എഐ ഗ്രാഫിക്സ് തനിയെ ഓട്ടോമേറ്റ്?', [('A', 'wide', 'രാഹുലേ, ഗ്രാഫിക്സ് വീണ്ടും വീണ്ടും മാറ്റണം.'), ('V', 'V', 'നേഹേ, എന്താ? സമയം കളയുന്നു.'), ('A', 'A', 'പ്രോസസ് ഓട്ടോമേറ്റ് ചെയ്യാം.'), ('V', 'wide', 'വീണ്ടും വീണ്ടും വേണ്ട.')],
 'ഓട്ടോമേറ്റഡ് പ്രോസസ്\nസമയം ലാഭിക്കും.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='ബിസിനസിനായി ഗ്രാഫിക്സ് തയ്യാറാക്കണോ? ഓട്ടോമേഷൻ സഹായിക്കും. നിങ്ങളുടെ ഡിസൈൻ പ്രോസസ് എങ്ങനെയിരിക്കുന്നു?',
 cap_en='Do you need graphics for business? Automation helps. How is your design process?',
 cap_mg='Biz-kkayi graphics thayaraakkanayo? Automation sahayikkum. Ningalude design process enganeyirikunnu?')

duo('acd052', 'shop_owner', 'B', 'teashop', 'എഐ കണ്ടന്റ് പേജ് ഓട്ടോമേറ്റഡ്?', [('A', 'wide', 'വിഷ്ണൂ, പേജ് തനിയെ പോസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'അനൂ, എന്താ? എങ്ങനെ?'), ('A', 'A', 'ഷെഡ്യൂൾ ചെയ്ത സിസ്റ്റം വേണം.'), ('V', 'wide', 'നിങ്ങൾക്ക് സമയം ലഭിക്കും.')],
 'ഓട്ടോമേറ്റഡ് പേജ്\nനിങ്ങളെ ഇളവ് ചെയ്യും.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ബിസിനസ് പേജ് തനിയെ പോസ്റ്റ് ചെയ്യണോ? ഓട്ടോമേഷൻ സഹായിക്കും. നിങ്ങളുടെ പേജ് ചേഞ്ച് ചെയ്യണോ?',
 cap_en='Should a business page post itself? Automation helps. Do you want to change your page?',
 cap_mg='Biz page thanie post cheyyanayo? Automation sahayikkum. Ningalude page change cheyyanayo?')

duo('acd053', 'creator_business', 'A', 'home', 'എഐ കണ്ടന്റിൽ പിഴവ് സംഭവിക്കുമോ?', [('A', 'wide', 'അരുണേ, എഐ എഴുതിയത് ശരിയാണോ?'), ('V', 'V', 'സ്നേഹേ, എന്താ? പരിശോധിക്കണം.'), ('A', 'A', 'റൂൾസ് ഇല്ലാത്തപ്പോൾ പിഴവ്.'), ('V', 'wide', 'ശരിയായ ഗൈഡ് ലൈൻ വേണം.')],
 'റൂൾസ് കൂടിയാൽ മാത്രം\nപിഴവ് ഇല്ല.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ബിസിനസ് കണ്ടന്റിൽ പിഴവ് സംഭവിക്കണോ? റൂൾസ് വേണം. ഈ വിഡിയോ ഒരു സുഹൃത്ത് നணാവിന് അയയ്ക്കൂ.',
 cap_en='Should mistakes happen in business content? Rules are needed. Send this video to a shop friend.',
 cap_mg='Biz content-il pizzav sambhavikkunayo? Rules venam. Ie video oru suhramath nanavil ayaykoo.')
