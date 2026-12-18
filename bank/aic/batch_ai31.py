# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd139', 'shop_owner', 'A', 'shop', 'ഷോപ്പിലെ കണ്ടന്റ് AI എഴുതുമ്പോൾ \nഇത് ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിലെ പോസ്റ്റുകൾക്ക് അടിക്കുറിപ്പ് എഴുതാൻ എഐ ഉപയോഗിക്കുന്നുണ്ട്, പക്ഷെ പേര് മാറുന്നു.'), ('V', 'V', 'ബിനൂ, എഐ ഉപയോഗിക്കുമ്പോൾ അതിന് വ്യക്തമായ നിയമങ്ങൾ ആദ്യം തന്നെ നൽകണം.'), ('A', 'A', 'അതെങ്ങനെയാണ് ചെയ്യാറുള്ളത്?'), ('V', 'wide', 'എന്തൊക്കെ പറയണം, ഏതൊക്കെ വാക്കുകൾ ഒഴിവാക്കണം എന്ന് സിസ്റ്റത്തിന് പറഞ്ഞു കൊടുക്കണം.'), ('V', 'V', 'നിയമങ്ങൾ കൃത്യമല്ലെങ്കിൽ എഐ ഒരേ കാര്യം തന്നെ ആവർത്തിച്ച് എഴുതാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ ഓരോ പോസ്റ്റും നോക്കി ഉറപ്പ് വരുത്തണം അല്ലെ?')],
 'കൃത്യമായ നിയമങ്ങൾ \nആദ്യം നൽകുക', topics.CTAS['aic'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേജിലെ കണ്ടന്റ് എഐ വഴി ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. കൃത്യമായ നിയമങ്ങൾ നൽകിയില്ലെങ്കിൽ തെറ്റുകൾ വരാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Important tips for using AI for your business content. Learn why setting rules is crucial for quality. DM for more details.',
 cap_mg='Business page content AI vazhi cheyyumpol ee karyangal sradhikkuka. Rules koduthillenkil mistakes varam. Kooduthal ariyan message cheyyoo.')

duo('acd140', 'busy_owner', 'A', 'office', 'എല്ലാ ദിവസവും പേജിൽ \nപോസ്റ്റ് വരാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, തിരക്ക് കാരണം ഇൻസ്റ്റഗ്രാമിൽ എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'നേഹേ, എഐ ടൂളുകൾ ഉപയോഗിച്ച് കണ്ടന്റ് പ്ലാൻ ചെയ്ത് ഓട്ടോമാറ്റിക് ആയി പോസ്റ്റ് ചെയ്യാം.'), ('A', 'A', 'അത് തനിയെ നടക്കുമോ?'), ('V', 'wide', 'സ്ക്രിപ്റ്റും ഗ്രാഫിക്സും എഐ വഴി തയ്യാറാക്കി ഒരു സിസ്റ്റത്തിൽ ഷെഡ്യൂൾ ചെയ്യുകയാണ് രീതി.'), ('V', 'V', 'പക്ഷെ ഓരോ ബിസിനസിനും വേണ്ട ഫീച്ചറുകൾ മാറുന്നതിനനുസരിച്ച് ഇതിന്റെ രീതിയും മാറും.'), ('A', 'wide', 'എങ്കിൽ എനിക്ക് അത്യാവശ്യം വേണ്ട കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം.')],
 'സിസ്റ്റം ഉണ്ടെങ്കിൽ \nദിവസവും പോസ്റ്റ്', topics.CTAS['aic'][0], theme='new',
 cap_ml='തിരക്കുള്ള ബിസിനസ് ഉടമകൾക്ക് എല്ലാ ദിവസവും സോഷ്യൽ മീഡിയയിൽ പോസ്റ്റ് ചെയ്യാൻ എഐ സിസ്റ്റം സഹായിക്കും. ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് നോക്കാം. നിങ്ങളുടെ അഭിപ്രായം താഴെ പറയൂ.',
 cap_en='AI automation helps busy business owners post daily on social media. Understand how the scheduling system works. Let us know your thoughts.',
 cap_mg='Thirakkulla business ownersinu ella divasavum post cheyyan AI system sahayikkum. Ithu engane work cheyunnu ennu nokkam. Ningalude abhiprayam thazhe parayoo.')

duo('acd142', 'coach', 'A', 'classroom', 'എഐ സ്ക്രിപ്റ്റുകൾ ബിസിനസിന് \nഅനുയോജ്യമാണോ?', [('A', 'wide', 'ആദർശേ, എന്റെ കോഴ്സിനായി എഐ വഴി സ്ക്രിപ്റ്റുകൾ എഴുതാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും, പക്ഷെ അതിൽ നിങ്ങളുടെ വോയിസ് കൂടി വരാൻ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'അതെങ്ങനെയാണ് സെറ്റ് ചെയ്യുന്നത്?'), ('V', 'wide', 'നിങ്ങളുടെ ശൈലി എങ്ങനെയുള്ളതാണ് എന്ന് എഐ സിസ്റ്റത്തിന് മുൻകൂട്ടി നൽകണം.'), ('V', 'V', 'ഇത് ഓരോ വ്യക്തിക്കും വ്യത്യസ്തമായതിനാൽ കൃത്യമായ പ്ലാനിംഗ് ആവശ്യമാണ്.'), ('A', 'wide', 'അപ്പോൾ എന്റെ തനതായ ശൈലി നിലനിർത്താൻ പറ്റും.')],
 'നിങ്ങളുടെ ശൈലി \nഎഐക്ക് പഠിപ്പിക്കുക', topics.CTAS['aic'][0], theme='faq',
 cap_ml='ബിസിനസ് സ്ക്രിപ്റ്റുകൾ എഐ വഴി തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ തനതായ ശൈലി നിലനിർത്താൻ ഇത് സഹായിക്കും. ചോദ്യങ്ങൾ താഴെ ചോദിക്കാം.',
 cap_en='Things to note when creating business scripts using AI. Maintain your unique brand voice. Ask your questions below.',
 cap_mg='Business scripts AI vazhi thayyarakkumpol sradhikkenda karyangal. Ningalude unique style nilanirthan ithu sahayikkum. Chodyangal thazhe chodikkyam.')

duo('acd143', 'shop_owner', 'A', 'teashop', 'എഐ കണ്ടന്റ് വന്നാൽ \nപിന്നെ പേടിക്കണ്ടേ?', [('A', 'wide', 'വിഷ്ണൂ, എഐ സിസ്റ്റം വെച്ചാൽ പിന്നെ പേജിലെ കാര്യങ്ങൾ ഒന്നും നോക്കണ്ടേ?'), ('V', 'V', 'അനൂ, അങ്ങനെയല്ല, എഐ എഴുതുന്ന കാര്യങ്ങളിൽ പിഴവുകൾ ഇല്ലെന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'സിസ്റ്റം തനിയെ എല്ലാം ചെയ്യില്ലേ?'), ('V', 'wide', 'പോസ്റ്റ് ചെയ്യും, പക്ഷെ അതിലെ വിവരങ്ങൾ കൃത്യമാണോ എന്ന് നമ്മൾ നോക്കണം.'), ('V', 'V', 'പലപ്പോഴും ഒരേ കാര്യങ്ങൾ ആവർത്തിച്ചു വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ ഇടയ്ക്ക് ഒന്ന് നോക്കുന്നത് നല്ലതാണ്.')],
 'എഐ വന്നാലും \nപരിശോധന വേണം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ കണ്ടന്റ് സിസ്റ്റം ഉപയോഗിക്കുമ്പോഴും ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഓട്ടോമേഷൻ വന്നാലും ക്വാളിറ്റി ചെക്ക് ചെയ്യുക. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Crucial points to note even when using an AI content system. Always perform quality checks. Message to learn more.',
 cap_mg='AI content system upayogikkumpozhum sradhikkenda pradhana karyangal. Automation vannalum quality check cheyyuka. Kooduthal ariyan message cheyyoo.')

