# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd090', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീമിന്റെ ലീഡ്സ് എല്ലാം\nഒരിടത്ത് കാണണോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ സെയിൽസ് ടീമിലെ ഓരോരുത്തരും ആരെയാണ് വിളിക്കുന്നത് എന്ന് എനിക്ക് അറിയാൻ കഴിയുന്നില്ല.'), ('V', 'V', 'നേഹേ, അതിന് എല്ലാ ടീം അംഗങ്ങളെയും ഒരു സിആർഎം സിസ്റ്റത്തിലേക്ക് മാറ്റിയാൽ മതി.'), ('A', 'A', 'അപ്പോൾ എനിക്ക് എല്ലാ വിവരങ്ങളും കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓരോ സ്റ്റാഫും എത്ര എൻക്വയറികൾ കൈകാര്യം ചെയ്യുന്നു എന്ന് നിങ്ങൾക്ക് ഡാഷ്ബോർഡിൽ കാണാം.'), ('V', 'V', 'ഏതൊക്കെ ഡീൽ ക്ലോസ് ആയി എന്നും ഏതൊക്കെ നടക്കുന്നു എന്നും പെട്ടെന്ന് മനസ്സിലാക്കാം.'), ('A', 'wide', 'ടീമിനെ മാനേജ് ചെയ്യാൻ ഇത് വലിയ സഹായമാകുമല്ലോ.')],
 'സെയിൽസ് ടീമിനെ\nസ്മാർട്ട് ആക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീമിനെ കൂടുതൽ കാര്യക്ഷമമാക്കാൻ ഒരു സിആർഎം സഹായിക്കും. എല്ലാ ലീഡുകളും ഒരിടത്ത് കാണാനും വിലയിരുത്താനും സാധിക്കും. ഈ മാറ്റം നിങ്ങളുടെ ബിസിനസ്സിൽ വേണോ?',
 cap_en="Monitor your sales team's performance easily with a centralized CRM. Track every lead status in real-time. Ready to upgrade your sales process?",
 cap_mg='Sales team-inte activities track cheyyan CRM sahayikkum. Leads ellam oridathu kaanam. Ee maattam ningalkku veno?')

duo('crd091', 'real_estate', 'B', 'hotellobby', 'റിയൽ എസ്റ്റേറ്റ് ലീഡുകൾ\nകൈവിട്ടു പോകുന്നുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, പ്രോപ്പർട്ടി അന്വേഷിച്ചു വരുന്നവരുടെ നമ്പറുകൾ പലയിടത്തായി ചിതറിക്കിടക്കുകയാണ്.'), ('V', 'V', 'നീതൂ, ഒരു കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം ഉണ്ടെങ്കിൽ എല്ലാ അന്വേഷണങ്ങളും ഒരിടത്ത് വരും.'), ('A', 'A', 'സൈറ്റ് വിസിറ്റ് കഴിഞ്ഞവരെ എങ്ങനെ തിരിച്ചറിയും?'), ('V', 'wide', 'അവരെ സ്റ്റാറ്റസ് അനുസരിച്ച് തരംതിരിക്കാം, വിസിറ്റ് കഴിഞ്ഞവർക്ക് പ്രത്യേക ടാഗ് നൽകാം.'), ('V', 'V', 'ഓരോരുത്തർക്കും എപ്പോഴാണ് തിരിച്ചു വിളിക്കേണ്ടത് എന്ന് സിസ്റ്റം ഓർമ്മിപ്പിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ ഒരു കസ്റ്റമറെ പോലും മറന്നു പോകില്ലല്ലോ.')],
 'ഓരോ അന്വേഷണവും\nവിലപ്പെട്ടതാണ്', topics.CTAS['crm'][0], theme='faq',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് ബിസിനസ്സിൽ വരുന്ന ഓരോ എൻക്വയറിയും കൃത്യമായി ട്രാക്ക് ചെയ്യാൻ സിആർഎം ഉപയോഗിക്കാം. സൈറ്റ് വിസിറ്റും ഫോളോ അപ്പുകളും ഇനി മറക്കില്ല. കൂടുതൽ വിവരങ്ങൾക്കായി ബന്ധപ്പെടൂ.',
 cap_en='Never lose a real estate lead again. Track site visits and follow-ups systematically with a CRM. Want to know how to set this up?',
 cap_mg='Real estate leads onnum nashtapedathe nokkan CRM upayogikkam. Site visits-um follow-up-um krithyamayi nadakkum. Kooduthal ariyano?')
