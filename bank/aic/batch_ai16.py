# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd069', 'busy_owner', 'A', 'cafe', 'എഐക്ക് റൂൾസ് കൊടുത്തില്ലെങ്കിൽ\nബിസിനസ് പാളുമോ?', [('A', 'wide', 'റോഷാ, എന്റെ പേജിൽ എഐ വഴി പോസ്റ്റ് ഇടാൻ തുടങ്ങിയാൽ എല്ലാം സേഫ് ആണോ?'), ('V', 'V', 'ആൽവിനേ, എന്ത് പറയണം, എന്ത് പറയരുത് എന്ന് എഐക്ക് കൃത്യമായി പറഞ്ഞു കൊടുക്കണം.'), ('A', 'A', 'അത് ചെയ്തില്ലെങ്കിൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'നിങ്ങളുടെ ബ്രാൻഡിന് ചേരാത്ത കാര്യങ്ങൾ എഐ എഴുതി വെക്കാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഓട്ടോമേഷൻ ചെയ്യുമ്പോഴും ബിസിനസിന്റെ തനിമ നിലനിർത്താൻ റൂൾസ് വേണം.'), ('A', 'wide', 'അപ്പോൾ ടൂൾസ് മാത്രം പോരാ, കൃത്യമായ പ്ലാനിംഗും വേണം.')],
 'നിങ്ങളുടെ ബ്രാൻഡ്\nനിങ്ങളുടെ റൂൾസ്', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ കണ്ടന്റ് സിസ്റ്റം ഉപയോഗിക്കുമ്പോൾ വരുത്തുന്ന തെറ്റുകൾ ഒഴിവാക്കാം. നിങ്ങളുടെ ബിസിനസ്സ് രീതികൾ എഐയെ പഠിപ്പിക്കുക. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Avoid mistakes while using AI for business content. Set clear rules for your brand voice. Message us to learn more.',
 cap_mg='AI content system upayogikkumpol thettukal ozhivakkamo? Ningalude business reethikal AI-ye padippikkuka. Message cheyyoo.')

duo('acd070', 'coach', 'B', 'home', 'എഐ എഴുതുന്ന കണ്ടന്റ്\nവിശ്വസിക്കാമോ?', [('A', 'wide', 'അരുണേ, എന്റെ കോഴ്സിന്റെ വിവരങ്ങൾ എഐ എഴുതിയാൽ അത് കൃത്യമാകുമോ?'), ('V', 'V', 'സ്നേഹേ, എഐ ടൂളുകൾക്ക് വിവരങ്ങൾ നൽകുന്നത് നിങ്ങളാണ്, അത് പരിശോധിക്കണം.'), ('A', 'A', 'അതായത് എഐ എഴുതിയത് അതുപോലെ ഇടരുത് എന്നാണോ?'), ('V', 'wide', 'അതെ, ഭാഷാപരമായ തെറ്റുകളോ വിവരക്കേടുകളോ ഉണ്ടോ എന്ന് നോക്കണം.'), ('V', 'V', 'നിങ്ങളുടെ അറിവും എഐയുടെ വേഗതയും ചേരുമ്പോഴാണ് നല്ല കണ്ടന്റ് വരുന്നത്.'), ('A', 'wide', 'അപ്പോൾ ഹ്യൂമൻ ടച്ച് എപ്പോഴും വേണം.')],
 'എഐ വേഗതയ്ക്ക്\nനിങ്ങൾ ക്വാളിറ്റിക്ക്', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ എഴുതുന്ന കണ്ടന്റിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബിസിനസ് പേജുകളിൽ വിശ്വസനീയമായ വിവരങ്ങൾ നൽകാൻ ഇത് ശ്രദ്ധിക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Is AI-generated content reliable for your business? Learn why human verification is important. Comment your doubts.',
 cap_mg='AI ezhuthunna content-il sradhikkanam. Business page-ukalil nalla content nalkaan ee karyangal sradhikkuka. Comment cheyyoo.')

duo('acd071', 'busy_owner', 'A', 'gulfoffice', 'ബിസിനസ് തിരക്കാണോ?\nകണ്ടന്റ് എഐ നോക്കട്ടെ!', [('A', 'wide', 'ആസിഫേ, ബിസിനസ് തിരക്ക് കാരണം പേജിൽ പോസ്റ്റ് ഇടാൻ സമയം കിട്ടുന്നില്ല.'), ('V', 'V', 'ഷഹാനേ, എഐ കണ്ടന്റ് സിസ്റ്റം വഴി ഇത് എളുപ്പമാക്കാം.'), ('A', 'A', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് പേജ് നോക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, കണ്ടന്റ് പ്ലാൻ ചെയ്ത് ഓട്ടോമേറ്റ് ചെയ്താൽ മതി.'), ('V', 'V', 'നിങ്ങളുടെ നിർദ്ദേശങ്ങൾ അനുസരിച്ച് സിസ്റ്റം വർക്ക് ചെയ്യും.'), ('A', 'wide', 'ഇതൊരു വലിയ ആശ്വാസമാകുമല്ലോ, എന്റെ സുഹൃത്തിനോട് പറയണം.')],
 'ഈ വീഡിയോ അയക്കൂ\nനിങ്ങളുടെ സുഹൃത്തിന്', topics.CTAS['aic'][0], theme='crm',
 cap_ml='തിരക്കുള്ള ബിസിനസ് ഉടമകൾക്ക് എഐ കണ്ടന്റ് സിസ്റ്റം വലിയ സഹായമാണ്. ഈ വിവരം അറിയേണ്ട നിങ്ങളുടെ സുഹൃത്തിന് വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='AI content systems are a lifesaver for busy business owners. Share this video with a friend who needs this.',
 cap_mg='Thirakkulla business owners-nu AI content system valiya sahayamanu. Ee video ningalude friend-nu ayachu kodukkoo.')

