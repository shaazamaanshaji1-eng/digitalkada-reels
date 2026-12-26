# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd163', 'real_estate', 'A', 'hotellobby', 'സിആർഎം റെഡിമേഡ് വേണോ\nഅതോ കസ്റ്റം വേണോ?', [('A', 'wide', 'ജെയ്സൺ, റിയൽ എസ്റ്റേറ്റ് എൻക്വയറികൾക്ക് റെഡിമേഡ് സിആർഎം ആണോ കസ്റ്റം സിആർഎം ആണോ നല്ലത്?'), ('V', 'V', 'നീതൂ, നിങ്ങളുടെ ബിസിനസ്സ് രീതികളും ആവശ്യമായ ഫീച്ചറുകളും ആണ് അത് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'വിലയിൽ വ്യത്യാസം വരുമോ?'), ('V', 'wide', 'ആവശ്യമായ മാറ്റങ്ങളും യൂസറുകളുടെ എണ്ണവും അനുസരിച്ച് ചെലവ് മാറും.'), ('V', 'V', 'തനതായ ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ കസ്റ്റം സിആർഎം രീതി തിരഞ്ഞെടുക്കുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ആവശ്യങ്ങൾ കൃത്യമായി പഠിച്ചിട്ട് തീരുമാനിക്കാം.')],
 'ആവശ്യങ്ങൾ നോക്കൂ\nസിആർഎം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='റെഡിമേഡ് സിആർഎം വേണോ അതോ കസ്റ്റം ആയി ഉണ്ടാക്കണോ എന്ന് ആശയക്കുഴപ്പമുണ്ടോ? നിങ്ങളുടെ ബിസിനസ്സ് പ്രോസസ്സ്, ഫീച്ചറുകൾ, യൂസറുകളുടെ എണ്ണം എന്നിവ അനുസരിച്ച് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കാം. ശരിയായ സിആർഎം തിരഞ്ഞെടുക്കുന്നതിന് മുൻപ് എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിയണ്ടേ?',
 cap_en='Wondering whether to choose a ready-made CRM or get a custom one built for your business? Features, team size, and specific workflows dictate what works best. Understand your options before committing to a setup. Need guidance on deciding?',
 cap_mg='Readymade CRM aano custom CRM aano nallathu? Business process-um team size-um anusarichu maathrame ithu theerumanikkan kaazhiyoolu. Ningalude avasyangalenthanu ennu ariyano?')

duo('crd164', 'education_agent', 'B', 'classroom', 'സ്റ്റാഫ് മാറിയാൽ\nപഴയ ലീഡ്സ് എവിടെപ്പോകും?', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ സ്ഥാപനത്തിലെ സ്റ്റാഫ് മാറുമ്പോൾ പഴയ വിദ്യാർത്ഥികളുടെ വിവരങ്ങൾ കിട്ടാതെ പോകുന്നു.'), ('V', 'V', 'നിമ്മീ, ഒരു കേന്ദ്രീകൃത സിആർഎം ഉണ്ടെങ്കിൽ ഈ പ്രശ്നം വരില്ല.'), ('A', 'A', 'അത് എങ്ങനെയാണ് സഹായിക്കുന്നത്?'), ('V', 'wide', 'എല്ലാ ഫോൺ കോളുകളുടെ കുറിപ്പുകളും എൻക്വയറി വിവരങ്ങളും സിആർഎമ്മിൽ നിലനിൽക്കും.'), ('V', 'V', 'പുതിയ സ്റ്റാഫ് വന്നാലും പെട്ടെന്ന് തന്നെ ആ വിവരങ്ങൾ ഉപയോഗിച്ച് സംസാരം തുടരാം.'), ('A', 'wide', 'എന്നാൽ എല്ലാ വിവരങ്ങളും ഉടൻ തന്നെ സിആർഎമ്മിലേക്ക് മാറ്റാം.')],
 'സ്റ്റാഫ് മാറിയാലും\nഡാറ്റ സുരക്ഷിതം', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സ്ഥാപനത്തിലെ ജീവനക്കാർ മാറുമ്പോൾ കസ്റ്റമർ വിവരങ്ങളും എൻക്വയറികളും നഷ്ടപ്പെടുന്നുണ്ടോ? ഒരു പൊതു സിആർഎം ഉപയോഗിച്ചാൽ മുഴുവൻ വിവരങ്ങളും സുരക്ഷിതമായി ഒരിടത്ത് നിലനിൽക്കും. പുതിയ ടീം അംഗങ്ങൾക്ക് എളുപ്പത്തിൽ കാര്യങ്ങൾ മനസ്സിലാക്കാം. ബിസിനസ് ഡാറ്റ സുരക്ഷിതമാക്കാൻ ഇത് സഹായിക്കില്ലേ?',
 cap_en='Losing track of student enquiries when team members leave? A central CRM retains all notes and context so new staff can resume conversations without friction. Protect your business data effectively. Want to set up a central repository for your leads?',
 cap_mg='Staff maarumbol leads nashtapedunno? CRM undenkil ella history-yum notes-um safe aayi kedakkum. Puthiya staff-inulla work easy aakan ithu sahayeekkum. Ithinakaryam ariyo?')
