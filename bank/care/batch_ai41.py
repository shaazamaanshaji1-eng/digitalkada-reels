# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd184', 'nri_business', 'A', 'gulfoffice', 'നാട്ടിലെ ബിസിനസിന് ഡൊമെയ്ൻ\nസ്വന്തം പേരിൽ വേണോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ\nഡൊമെയ്ൻ സ്വന്തം പേരിൽ വേണോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും സ്വന്തം പേരിൽ തന്നെ\nരജിസ്റ്റർ ചെയ്യണം.'), ('A', 'A', 'ഇത് എന്തിന് ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'മറ്റുള്ളവർ വാങ്ങി വെച്ചാൽ\nപിന്നീട് വലിയ ബുദ്ധിമുട്ടാകും.'), ('V', 'V', 'ആദ്യം തന്നെ നിങ്ങളുടെ ബ്രാൻഡ് പേരിൽ\nഡൊമെയ്ൻ വാങ്ങി വെക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ ബുക്ക് ചെയ്യാം.')],
 'ബ്രാൻഡ് പേര് ആദ്യം തന്നെ\nഡൊമെയ്ൻ ആയി സ്വന്തമാക്കുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ സ്വന്തം പേരിൽ വാങ്ങേണ്ടത് എന്തുകൊണ്ട്? പ്രവാസികളും നാട്ടിലെ സംരംഭകരും അറിഞ്ഞിരിക്കേണ്ട കാര്യം.',
 cap_en='Why should you register your domain in your own name when starting a business? An important tip for business owners.',
 cap_mg='Naattil puthiya business thudangumbol domain swantham peril vangendathu enthu kondu? Sambharambhakkar arinjirikkenda karyam.')

duo('dmt185', 'old_website', 'B', 'home', 'വെബ്സൈറ്റ് ചെലവ് തീരുമാനിക്കുന്നത്\nഎങ്ങനെ എന്ന് അറിയാമോ?', [('A', 'wide', 'അരുണേ, വെബ്സൈറ്റ് ചെലവ് എങ്ങനെയാണ്\nതീരുമാനിക്കുന്നത്?'), ('V', 'V', 'സ്നേഹേ, പേജുകളുടെ എണ്ണവും ഫീച്ചറുകളും\nചെലവിനെ സ്വാധീനിക്കും.'), ('A', 'A', 'അത് എന്തൊക്കെയാണ്?'), ('V', 'wide', 'ആവശ്യമായ ഡിസൈനും ടൂളുകളും\nപ്രൊജക്റ്റിന് അനുസരിച്ച് മാറും.'), ('V', 'V', 'ഹോസ്റ്റിംഗ് തുകയും ഇതിൽ ഉൾപ്പെടും.'), ('A', 'wide', 'ഞാൻ എന്റെ ആവശ്യങ്ങൾ\nകൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ആവശ്യങ്ങൾക്ക് അനുസരിച്ച്\nചെലവുകൾ വ്യത്യാസപ്പെടാം', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മാണ ചെലവ് ഏതൊക്കെ കാര്യങ്ങളെ ആശ്രയിച്ചാണ് മാറുന്നത്? ഒരു പ്രൊജക്റ്റ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിച്ചു മനസ്സിലാക്കണം എന്ന് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What factors actually determine the cost of a business website? Send this to a friend who is planning a new website.',
 cap_mg='Website nirmana chilavu ethokke karyangale ashrayichaanu marunnathu? Oru project plan cheyyumbol enthellam chodichu manassilakkanamennu koottukaran aydhu kodukku.')

