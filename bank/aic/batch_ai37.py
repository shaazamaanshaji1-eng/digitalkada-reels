# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd166', 'shop_owner', 'B', 'shop', 'എഐ കണ്ടന്റിൽ\nമനുഷ്യന്റെ ഇടപെടൽ വേണോ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിലെ പോസ്റ്റുകൾ ഇടാൻ എഐ ഉപയോഗിക്കുന്നുണ്ട്, ഇനി ഞാൻ ഒന്നും നോക്കേണ്ടല്ലോ?'), ('V', 'V', 'ബിനൂ, അത് പാടില്ല, എഐ കണ്ടന്റ് എഴുതി തന്നാലും അത് ശരിയാണോ എന്ന് നമ്മൾ പരിശോധിക്കണം.'), ('A', 'A', 'എല്ലാം എഐ തന്നെ ചെയ്യുന്നതല്ലേ നല്ലത്, നമുക്ക് സമയം ലാഭിക്കാമല്ലോ?'), ('V', 'wide', 'സിസ്റ്റത്തിന് നമ്മൾ കൃത്യമായ റൂൾസ് കൊടുത്തില്ലെങ്കിൽ ഒരേ കാര്യങ്ങൾ തന്നെ ആവർത്തിച്ചു വരാം.'), ('V', 'V', 'ഓരോ ബിസിനസും വ്യത്യസ്തമാണ്, അത് മനസ്സിലാക്കി കണ്ടന്റ് മാറ്റം വരുത്താൻ നമ്മൾ തന്നെ വേണം.'), ('A', 'wide', 'അപ്പോൾ എഐ തരുന്ന ഐഡിയകൾ നോക്കി മാറ്റം വരുത്തുന്നത് ആയിരിക്കും ബുദ്ധി അല്ലേ?')],
 'എഐ സഹായിക്കും\nനിങ്ങൾ തീരുമാനിക്കണം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ബിസിനസിൽ കൊണ്ടുവരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. സിസ്റ്റം എല്ലാം ചെയ്യുമെങ്കിലും ക്വാളിറ്റി ചെക്ക് അത്യാവശ്യമാണ്. നിങ്ങളുടെ ഷോപ്പിൽ ഇത് പരീക്ഷിച്ചോ?',
 cap_en='Important points to note when using AI content automation in business. Human quality checks are essential even with automation. Have you tried this in your shop?',
 cap_mg='AI content automation businessil konduvarumbol sradhikkyuka. System ellam cheyyumengilum quality check avasyamanu. Ningal ithu pareekshicho?')

duo('acd167', 'busy_owner', 'A', 'office', 'എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ\nഎഐ സിസ്റ്റം സഹായിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് തിരക്ക് കാരണം ഇൻസ്റ്റഗ്രാമിൽ പോസ്റ്റുകൾ ഇടാൻ ഒട്ടും സമയം കിട്ടുന്നില്ല.'), ('V', 'V', 'നേഹേ, എഐ ടൂളുകൾ ഉപയോഗിച്ച് ക്യാപ്ഷനുകളും സ്ക്രിപ്റ്റുകളും മുൻകൂട്ടി തയ്യാറാക്കാം.'), ('A', 'A', 'അത് ഓരോ ദിവസവും നമ്മൾ തന്നെ പോസ്റ്റ് ചെയ്യേണ്ടി വരില്ലേ?'), ('V', 'wide', 'അല്ല, ഇത് ഓട്ടോമാറ്റിക്കായി ഷെഡ്യൂൾ ചെയ്ത് കൃത്യസമയത്ത് പോസ്റ്റ് ചെയ്യാനുള്ള സംവിധാനമുണ്ട്.'), ('V', 'V', 'പക്ഷേ എന്ത് പറയണം, എന്ത് പറയരുത് എന്നുള്ള നിയമങ്ങൾ നമ്മൾ ആദ്യം തന്നെ സെറ്റ് ചെയ്യണം.'), ('A', 'wide', 'എങ്കിൽ പിന്നെ കണ്ടന്റ് പ്ലാൻ ചെയ്യുന്നത് എളുപ്പമാകുമല്ലോ, ഞാൻ ഇത് നോക്കട്ടെ.')],
 'സിസ്റ്റം ഓട്ടോമേറ്റ് ചെയ്യാം\nറൂൾസ് മറക്കരുത്', topics.CTAS['aic'][0], theme='new',
 cap_ml='ബിസിനസ് തിരക്കിനിടയിലും സോഷ്യൽ മീഡിയ ആക്റ്റീവ് ആക്കാൻ എഐ സിസ്റ്റം സഹായിക്കും. പോസ്റ്റുകൾ മുൻകൂട്ടി പ്ലാൻ ചെയ്ത് ഓട്ടോമേറ്റ് ചെയ്യാം. കൂടുതൽ അറിയണോ?',
 cap_en='AI systems can help keep your social media active despite business busy schedules. Plan and automate posts in advance. Want to know more?',
 cap_mg='Business thirakkinidaiyilum social media active akkan AI system sahayikkum. Posts munkootti plan cheythu automate cheyyam. Kooduthal ariyanamo?')

duo('acd171', 'busy_owner', 'B', 'gulfoffice', 'എഐ ഉപയോഗിച്ച്\nഗ്രാഫിക്സ് ഓട്ടോമേറ്റ് ചെയ്യാമോ?', [('A', 'wide', 'ആസിഫേ, പോസ്റ്റുകൾക്ക് വേണ്ട ലളിതമായ ഗ്രാഫിക്സുകൾ എഐ വഴി ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, പറ്റും, സിമ്പിൾ ഗ്രാഫിക്സുകളും ഡിസൈനുകളും തയ്യാറാക്കാൻ എഐ ടൂളുകൾ സഹായിക്കും.'), ('A', 'A', 'ഇത് നമുക്ക് തനിയെ പോസ്റ്റ് ചെയ്യത്തക്ക രീതിയിൽ സെറ്റ് ചെയ്യാമോ?'), ('V', 'wide', 'അതെ, ഒരു സിസ്റ്റം വഴി ഇവ ഓട്ടോമാറ്റിക്കായി ഷെഡ്യൂൾ ചെയ്ത് സോഷ്യൽ മീഡിയയിൽ എത്തിക്കാം.'), ('V', 'V', 'പക്ഷേ ഡിസൈൻ സ്റ്റൈലും കളറുകളും ബിസിനസ് ബ്രാൻഡിംഗിന് ചേരുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'എങ്കിൽ പിന്നെ ഗ്രാഫിക്സ് ഡിസൈനർ ഇല്ലാതെയും ചെറിയ കാര്യങ്ങൾ ചെയ്യാമല്ലോ.')],
 'ഡിസൈൻ ലളിതമാക്കാം\nബ്രാൻഡിംഗ് ശ്രദ്ധിക്കുക', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ ഉപയോഗിച്ച് സിമ്പിൾ ഗ്രാഫിക്സുകൾ എങ്ങനെ ഓട്ടോമേറ്റ് ചെയ്യാം? ബ്രാൻഡിംഗും ക്വാളിറ്റിയും ശ്രദ്ധിച്ചാൽ മികച്ച ഫലം ലഭിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='How to automate simple graphics using AI? Focus on branding and quality for best results. Want to know more about this?',
 cap_mg='AI upayogichu simple graphics engane automate cheyyam? Brandingum qualityum sradhichal mikacha phalam labhikkum. Ithinekkurichu kooduthal ariyanamo?')

