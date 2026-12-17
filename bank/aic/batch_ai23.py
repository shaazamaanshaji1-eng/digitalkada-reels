# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd104', 'shop_owner', 'A', 'shop', 'എഐ കണ്ടന്റ് ഉണ്ടല്ലോ,\nപിന്നെ എന്തിനാണ് മനുഷ്യർ?', [('A', 'wide', 'സുരേഷേ, എഐ ഉപയോഗിച്ച് പോസ്റ്റും ക്യാപ്ഷനും എല്ലാം തനിയെ വന്നോളുമല്ലോ, പിന്നെ എന്തിനാണ് മനുഷ്യർ നോക്കുന്നത്?'), ('V', 'V', 'ബിനൂ, എഐ ടൂളുകൾക്ക് കാര്യങ്ങൾ പറഞ്ഞു കൊടുക്കാൻ ഒരു മനുഷ്യൻ കൂടെ ഉണ്ടെങ്കിലേ കൃത്യമായ റിസൾട്ട് കിട്ടൂ.'), ('A', 'A', 'അത് തനിയെ എല്ലാം എഴുതിക്കോളില്ലേ?'), ('V', 'wide', 'എഴുതും, പക്ഷെ നിങ്ങളുടെ ബിസിനസിന്റെ രീതിയും എന്ത് പറയണം എന്ത് പറയരുത് എന്നുള്ള നിയമങ്ങളും നമ്മൾ പറഞ്ഞു കൊടുക്കണം.'), ('V', 'V', 'അല്ലെങ്കിൽ ഒരേ കാര്യങ്ങൾ തന്നെ വീണ്ടും വരാനും തെറ്റുകൾ സംഭവിക്കാനും സാധ്യതയുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ ക്വാളിറ്റി ചെക്ക് ചെയ്യാൻ ഒരാൾ വേണം അല്ലെ? ഞാൻ തന്നെ നോക്കാം.')],
 'എഐ സഹായിക്കും\nബുദ്ധി നിങ്ങളുടേതാകണം', topics.CTAS['aic'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേജിൽ എഐ കണ്ടന്റ് ഉപയോഗിക്കുന്നുണ്ടോ? ക്വാളിറ്റി ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇതാ. ഇത്തരം സിസ്റ്റങ്ങൾ എങ്ങനെ സെറ്റ് ചെയ്യാം എന്ന് നോക്കാം.',
 cap_en='Using AI for business content? Learn why human supervision is key for quality and accuracy in automated posting. Find out what rules you should set.',
 cap_mg='Business pagil AI content upayogikkunnundo? Quality urappakkan sradhikkyuka. Enthanu AI rules ennu nokkam.')

duo('acd105', 'busy_owner', 'B', 'office', 'എഐക്ക് റൂൾസ് നൽകിയില്ലെങ്കിൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'രാഹുലേ, എന്റെ സോഷ്യൽ മീഡിയ പേജിൽ എഐ വഴി തനിയെ പോസ്റ്റ് വരാൻ സെറ്റ് ചെയ്തു, പക്ഷെ ചിലതൊക്കെ അബദ്ധമാണ്.'), ('V', 'V', 'നേഹേ, എഐക്ക് കൃത്യമായ റൂൾസ് നൽകിയിട്ടുണ്ടോ? അത് കൊടുക്കാതെ വിട്ടാൽ വലിയ പ്രശ്നമാണ്.'), ('A', 'A', 'എന്ത് തരം പ്രശ്നങ്ങളാണ് വരിക?'), ('V', 'wide', 'നിങ്ങളുടെ ബ്രാൻഡിന് ചേരാത്ത കാര്യങ്ങൾ പറയാം, അല്ലെങ്കിൽ പഴയ വിവരങ്ങൾ തന്നെ ആവർത്തിച്ചു വന്നേക്കാം.'), ('V', 'V', 'ഓരോ ബിസിനസിന്റെയും ആവശ്യങ്ങൾ മാറുന്നതിനനുസരിച്ച് ഈ നിയമങ്ങളിലും മാറ്റം വരുത്തേണ്ടി വരും.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായ നിർദ്ദേശങ്ങൾ നൽകി സിസ്റ്റം പുതുക്കി കൊണ്ടിരിക്കണം.')],
 'കൃത്യമായ നിയമങ്ങൾ\nമികച്ച റിസൾട്ട്', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷനിൽ നിയമങ്ങൾക്കുള്ള പ്രാധാന്യം അറിയാമോ? തെറ്റുകൾ ഒഴിവാക്കാൻ ബിസിനസ് ഉടമകൾ ഇത് അറിഞ്ഞിരിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en="What happens if you don't set rules for your AI content system? Avoid repetitive and incorrect posts by setting clear guidelines. Learn more.",
 cap_mg='AI content automation sradhichillengil abhadham pattum. Rules engane nalkanam ennu nokkam. Ningalude abhiprayam parayu.')

duo('acd106', 'creator_business', 'A', 'home', 'എഐ ഗ്രാഫിക്സ് തനിയെ വരാൻ\nസാധ്യമാണോ?', [('A', 'wide', 'അരുണേ, ക്യാപ്ഷൻ മാത്രമല്ല, ഗ്രാഫിക്സും തനിയെ വരാൻ ഒരു സംവിധാനം ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, എഐ ടൂളുകൾ ഉപയോഗിച്ച് സിമ്പിൾ ഗ്രാഫിക്സും പോസ്റ്റുകളും ഓട്ടോമേറ്റ് ചെയ്യാൻ സാധിക്കും.'), ('A', 'A', 'അത് എങ്ങനെയാണ് വർക്ക് ചെയ്യുന്നത്?'), ('V', 'wide', 'നമ്മൾ നൽകുന്ന ഐഡിയകൾ അനുസരിച്ച് എഐ ഡിസൈനുകൾ തയ്യാറാക്കുകയും അത് ഓട്ടോമാറ്റിക് ആയി ഷെഡ്യൂൾ ചെയ്യുകയും ചെയ്യാം.'), ('V', 'V', 'ഓരോ പ്രോജക്ടിന്റെയും സ്വഭാവം അനുസരിച്ചാണ് ഇതിന്റെ ടൂളുകളും രീതികളും തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ഇത് സമയം ലാഭിക്കാൻ വലിയ ഉപകാരമാകും, കൂടുതൽ പഠിക്കണം.')],
 'ഡിസൈനുകളും ഇനി\nഓട്ടോമേറ്റ് ചെയ്യാം', topics.CTAS['aic'][0], theme='new',
 cap_ml='ഗ്രാഫിക്സ് ഡിസൈനുകൾ ഇനി എഐ വഴി ഓട്ടോമേറ്റ് ചെയ്യാം. ബിസിനസ് ഉടമകൾക്ക് സമയം ലാഭിക്കാൻ ഈ പുതിയ വിദ്യ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ നോക്കൂ.',
 cap_en='Automate your simple graphics using AI tools. Save time on content creation for your Kerala business. Learn how automation works for you.',
 cap_mg='Graphics design AI vazhi automate cheyyam. Samayam labhikkan ithu sahauikkum. Ningalkku ithu upayogapradhamano?')

duo('acd107', 'agency', 'B', 'cafe', 'എഐ കണ്ടന്റിലെ\nഈ പിഴവ് ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'റോഷാ, എന്റെ പേജിൽ എഐ എഴുതിയ കണ്ടന്റ് വരുന്നുണ്ട്, പക്ഷെ വായനക്കാർക്ക് വലിയ താല്പര്യം തോന്നുന്നില്ല.'), ('V', 'V', 'ആൽവിനേ, അത് എഐയുടെ മാത്രം ശൈലിയിൽ വരുന്നത് കൊണ്ടാണ്. അതിൽ നിങ്ങളുടെ പേജിന്റെ ഒരു രീതി കൂടി ചേർക്കണം.'), ('A', 'A', 'അതിന് എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'എന്ത് കണ്ടന്റ് വേണം എന്ന് എഐയോട് ചോദിക്കുന്ന രീതിയും അതിൽ വേണ്ട മാറ്റങ്ങളും നമ്മൾ കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('V', 'V', 'ഓരോ ബിസിനസിനും വേണ്ട കണ്ടന്റ് ടോണും വിവരങ്ങളും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, വെറുതെ പോസ്റ്റ് ചെയ്യുന്നത് കൊണ്ട് കാര്യമില്ല എന്ന് മനസ്സിലായി.')],
 'നിങ്ങളുടെ ശൈലി\nഎഐയിൽ ചേർക്കാം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ കണ്ടന്റ് മാത്രം പോസ്റ്റ് ചെയ്താൽ മതിയോ? നിങ്ങളുടെ ബിസിനസ് ശൈലി അതിൽ എങ്ങനെ കൊണ്ടുവരാം എന്ന് നോക്കാം. കൂടുതൽ വിവരങ്ങൾക്കായി ബന്ധപ്പെടൂ.',
 cap_en='Is AI content alone enough for your business page? Learn how to add your unique brand voice to AI-generated posts for better engagement.',
 cap_mg='AI content mathram pora, brand style koodi venam. Engagement kootan ithu sradhikkyuka. Ningalude abhiprayam parayu.')
