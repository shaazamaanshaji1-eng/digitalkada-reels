# aic: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd072', 'shop_owner', 'B', 'shop', 'എഐ റൂൾസ് ഇല്ലാതെ പോസ്റ്റ് ചെയ്താൽ?', [('A', 'wide', 'സുരേഷേ, എഐക്ക് റൂൾസ് കൊടുക്കാതെ വിട്ടാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ബിനൂ, പിശകുകൾ സംഭവിക്കാം. അപക്രമങ്ങൾ വരാം.'), ('A', 'A', 'എങ്ങനെ പ്രതിരോധിക്കാം?'), ('V', 'wide', 'എന്ത് പറയാം, എന്ത് പറയാൻ പാടില്ല എന്ന് നിർദ്ദേശിക്കണം.'), ('V', 'V', 'നിലവാരം പരിശോധിക്കാൻ മനുഷ്യൻ വേണം.'), ('A', 'wide', 'ഞാൻ ഇനി റൂൾസ് ക്രമീകരിക്കാം.')],
 'എഐയും മനുഷ്യനും\nസഹകരിച്ചാലേ നല്ലത്', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ബിസിനസ് പോസ്റ്റുകൾക്ക് എഐ ഉപയോഗിക്കുമ്പോൾ റൂൾസ് അനിവാര്യമാണ്. എന്ത് പറയാനാകും, എന്ത് ഒഴിവാക്കണം എന്ന് നിശ്ചയിക്കണം. നിലവാരം പരിശോധിക്കാൻ മനുഷ്യൻ വേണം. നിങ്ങളുടെ പേജിന് റൂൾസ് ഉണ്ടോ?',
 cap_en='Using AI for business posts requires clear rules. Decide what to say and what to avoid. Human quality checks are essential. Do you have rules for your page?',
 cap_mg='Business posts-ku AI use cheyyumbol rules anivaryama. Enthathe parayanam, enthu ozivakkam ennu nishchayikkam. Quality check-ku manushyan veyanam. Ninge page-ku rules undo?')

duo('acd073', 'busy_owner', 'B', 'office', 'എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ സമയം?', [('A', 'wide', 'രാഹുലേ, എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ സമയം ഇല്ല.'), ('V', 'V', 'നേഹേ, എഐ സിസ്റ്റം ഷെഡ്യൂൾ ചെയ്ത് പോസ്റ്റ് ചെയ്യാം.'), ('A', 'A', 'താനേ ചെയ്യുകയോ?'), ('V', 'wide', 'അതെ, മുന്നോട്ട് പോസ്റ്റുകൾ തയ്യാറാക്കി വയ്ക്കാം.'), ('V', 'V', 'മനുഷ്യൻ നിർദ്ദേശങ്ങൾ നൽകി നോക്കണം.'), ('A', 'wide', 'ഇതൊന്നിച്ച് ചെയ്യാൻ ശ്രമിക്കാം.')],
 'സമയം ലോൺ ചെയ്യാൻ\nഎഐ സിസ്റ്റം ഉപയോഗിക്കൂ', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ സമയം ഇല്ല. എഐ സിസ്റ്റം ഉപയോഗിച്ച് മുന്നോട്ട് പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യാം. മനുഷ്യൻ നിർദ്ദേശങ്ങൾ നൽകി നോക്കണം. നിങ്ങൾക്ക് സമയം ലോൺ ചെയ്യാൻ പറ്റുമോ?',
 cap_en='No time to post daily? AI systems can schedule posts in advance. Human guidelines are still needed. Can you save time with this method?',
 cap_mg='Every day post cheyyan samayam illa. AI system use chiyi future posts schedule cheyyam. Manushyan guidelines tharilno check cheyyanam. Ningalkku samayam save cheyyan pattumo?')

duo('acd075', 'agency', 'B', 'cafe', 'എഐ കണ്ടന്റ് പരിശോധിക്കാൻ വേണോ?', [('A', 'wide', 'റോഷാ, എഐ കണ്ടന്റ് പരിശോധിക്കാൻ വേണോ?'), ('V', 'V', 'ആൽവിനേ, അതെ, മനുഷ്യൻ പരിശോധിച്ചേ ഫലകരമാകൂ.'), ('A', 'A', 'എന്താണ് പരിശോധിക്കേണ്ടത്?'), ('V', 'wide', 'പിശകുകൾ, അപക്രമങ്ങൾ, സ്റ്റൈൽ മാറ്റം.'), ('V', 'V', 'റൂൾസ് ലംഘനം ഉണ്ടോ എന്ന് നോക്കണം.'), ('A', 'wide', 'ഞാൻ ടീമിന് നിർദ്ദേശിക്കാം.')],
 'എഐ ഔട്ട്പുട്ട്\nമനുഷ്യൻ പരിശോധിക്കണം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ കണ്ടന്റ് പരിശോധിക്കുന്നത് അനിവാര്യമാണ്. പിശകുകൾ, അപക്രമങ്ങൾ, സ്റ്റൈൽ മാറ്റം എന്നിവ മനുഷ്യൻ നോക്കണം. റൂൾസ് ലംഘനം ഉണ്ടോ എന്ന് പരിശോധിക്കണം. നിങ്ങളുടെ ടീം ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Human review of AI content is essential. Check for errors, inappropriateness, and style changes. Verify rule compliance. Is your team doing this?',
 cap_mg='AI content parishodikkunath anivaryama. Errors, inappropriateness, style changes manushyan nokkam. Rule violations undo ennu parishodikkam. Ninge team idhu cheyyunthundo?')

duo('acd076', 'shop_owner', 'A', 'teashop', 'എഐ പോസ്റ്റുകൾ മുന്നോട്ട് വയ്ക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, എഐ പോസ്റ്റുകൾ മുന്നോട്ട് വയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അതെ, സിസ്റ്റം ഷെഡ്യൂൾ ചെയ്ത് പോസ്റ്റ് ചെയ്യാം.'), ('A', 'A', 'എങ്ങനെ നിയന്ത്രിക്കാം?'), ('V', 'wide', 'എന്ത് പറയാം, എന്ത് ഒഴിവാക്കണം എന്ന് നിർദ്ദേശിക്കണം.'), ('V', 'V', 'നിലവാരം പരിശോധിക്കാൻ മനുഷ്യൻ വേണം.'), ('A', 'wide', 'ഞാൻ ഷെഡ്യൂൾ ക്രമീകരിക്കാം.')],
 'ഷെഡ്യൂൾ ചെയ്ത്\nപോസ്റ്റ് ചെയ്യാം', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ പോസ്റ്റുകൾ മുന്നോട്ട് വയ്ക്കാം. സിസ്റ്റം ഷെഡ്യൂൾ ചെയ്ത് പോസ്റ്റ് ചെയ്യും. എന്ത് പറയാം, എന്ത് ഒഴിവാക്കണം എന്ന് നിർദ്ദേശിക്കണം. നിങ്ങളുടെ പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യുന്നുണ്ടോ?',
 cap_en='You can schedule AI posts in advance. The system will post them automatically. Define what to say and what to avoid. Are you scheduling your posts?',
 cap_mg='AI posts future-ku veykkam. System schedule cheyth post cheyyum. Enthathe parayanam, enthu ozivakkam ennu nirdeshikkam. Ninge posts schedule cheyyunthundo?')

duo('acd077', 'coach', 'A', 'classroom', 'എഐ കണ്ടന്റ് സുരക്ഷിതമോ?', [('A', 'wide', 'ആദർശേ, എഐ കണ്ടന്റ് സുരക്ഷിതമോ?'), ('V', 'V', 'നിമ്മീ, റൂളുകൾ ഉണ്ടെങ്കിൽ സുരക്ഷിതമാണ്.'), ('A', 'A', 'എന്തൊക്കെ റൂളുകൾ?'), ('V', 'wide', 'ബിസിനസ് നിയമങ്ങൾ, അപക്രമങ്ങൾ ഒഴിവാക്കൽ.'), ('V', 'V', 'മനുഷ്യൻ നിലവാരം പരിശോധിക്കണം.'), ('A', 'wide', 'ഞാൻ റൂളുകൾ തയ്യാറാക്കാം.')],
 'റൂളുകൾ ഉണ്ടെങ്കിൽ\nസുരക്ഷിതമാണ്', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ കണ്ടന്റ് സുരക്ഷിതമാണോ എന്ന് റൂളുകൾ നിർണ്ണയിക്കും. ബിസിനസ് നിയമങ്ങൾ, അപക്രമങ്ങൾ ഒഴിവാക്കൽ എന്നിവ റൂളായി നൽകണം. മനുഷ്യൻ നിലവാരം പരിശോധിക്കണം. നിങ്ങളുടെ റൂളുകൾ സുരക്ഷിതമാണോ?',
 cap_en='AI content safety depends on rules. Business laws and avoiding inappropriateness should be rules. Human quality checks are needed. Are your rules safe?',
 cap_mg='AI content surakshithama ennu rules nirrnayikkum. Business laws, inappropriateness ozivakkal ennu rules-ayil tharikkam. Manushyan quality check veyanam. Ninge rules surakshithama?')

duo('act078', 'busy_owner', 'B', 'gulfoffice', '3 കാര്യം: എഐ റൂൾസ്', [('A', 'wide', 'ആസിഫേ, എഐക്ക് റൂൾസ് കൊടുക്കുമ്പോൾ 3 കാര്യം?'), ('V', 'V', 'ഷഹാനേ, ഒന്ന്, എന്ത് പറയാം. രണ്ട്, എന്ത് ഒഴിവാക്കണം.'), ('A', 'A', 'മൂന്നാ?'), ('V', 'wide', 'മൂന്ന്, ബ്രാൻഡ് സ്റ്റൈൽ പരിധി.'), ('V', 'V', 'ഇവ മനുഷ്യൻ പരിശോധിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ 3 റൂളുകൾ നൽകാം.')],
 '3 റൂളുകൾ നൽകി\nനിലവാരം ഉറപ്പ്', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐക്ക് റൂൾസ് കൊടുക്കുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം. എന്ത് പറയാം, എന്ത് ഒഴിവാക്കണം, ബ്രാൻഡ് സ്റ്റൈൽ പരിധി. മനുഷ്യൻ പരിശോധിക്കണം. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് പോസ്റ്റ് ചെയ്യൂ.',
 cap_en='When giving rules to AI, focus on 3 things. What to say, what to avoid, brand style limits. Human review is needed. Share this with your friend who posts.',
 cap_mg='AI-ku rules tharumbol 3 karyam sradhikkam. Enthathe parayanam, enthu ozivakkam, brand style limits. Manushyan check cheyyanam. Idhu ninge friend-ku post cheyyu.')

