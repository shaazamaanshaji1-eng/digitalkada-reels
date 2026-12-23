# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd134', 'sales_team', 'A', 'cafe', 'എക്സൽ ഷീറ്റിൽ ലീഡ്സ്:\nഎന്താണ് കുഴപ്പം?', [('A', 'wide', 'റോഷാ, ഞാൻ സെയിൽസ് ടീമിന് ലീഡ്സ് നൽകുന്നത് എക്സൽ ഷീറ്റിലാണ്.'), ('V', 'V', 'ആൽവിനേ, അതിൽ ഓരോ കസ്റ്റമറുടെയും നിലവിലെ അവസ്ഥ പെട്ടെന്ന് അറിയാൻ പ്രയാസമാണ്.'), ('A', 'A', 'അത് മാറ്റാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'സിആർഎം ഉപയോഗിച്ചാൽ പുതിയ എൻക്വയറി മുതൽ കച്ചവടം നടക്കുന്നത് വരെ ട്രാക്ക് ചെയ്യാം.'), ('V', 'V', 'ടീമിലെ ഓരോരുത്തരും എത്ര പേരെ വിളിച്ചു എന്ന് കൃത്യമായി കാണാൻ സാധിക്കും.'), ('A', 'wide', 'എങ്കിൽ അതായിരിക്കും നല്ലത്.')],
 'ടീം വർക്ക്\nഇനി സിംപിൾ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീം ഇപ്പോഴും എക്സൽ ഷീറ്റിലാണോ വിവരങ്ങൾ സൂക്ഷിക്കുന്നത്? കസ്റ്റമർ വിവരങ്ങൾ ഒരിടത്ത് കൃത്യമായി കാണാൻ സിആർഎം സഹായിക്കും. നിങ്ങളുടെ ടീമിന് ഇത് ആവശ്യമാണോ?',
 cap_en='Is your sales team still using Excel sheets for leads? A CRM makes it easy to track the status of every customer and team performance. Does your business need a better system?',
 cap_mg='Excel sheet-il leads vekkunathil chila prashnangal und. CRM upayogichal team-inte performance krithyamayi ariyam. Ningalude business-inu ithu avashyamano?')
