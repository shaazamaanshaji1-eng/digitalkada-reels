# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd074', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീം ലീഡ്സ് പലയിടത്താണോ?', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീം ലീഡ്സ് പലയിടത്താണോ?'), ('V', 'V', 'നേഹേ, എല്ലാ ലീഡുകളും ഒരിടത്ത് കാണണം.'), ('A', 'A', 'എക്സലിൽ നോക്കിയാൽ പോരെ?'), ('V', 'wide', 'ആളുകൾ മാറുമ്പോൾ ഡാറ്റ കിട്ടില്ല.'), ('V', 'V', 'സിആർഎം സിസ്റ്റം വഴി നോക്കാം.'), ('A', 'wide', 'ഇത് ഉടനെ ശരിയാക്കണം.')],
 'എല്ലാ ലീഡുകളും ഒരിടത്ത് വേണം\nഡാറ്റ നഷ്ടപ്പെടാതെ സൂക്ഷിക്കൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിന്റെ ലീഡ്സ് ഒരിടത്ത് ആക്കാൻ സിആർഎം സഹായിക്കും. പുതിയ സിസ്റ്റം തുടങ്ങുമ്പോൾ എന്തൊക്കെ നോക്കണം? നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ ഉപയോഗിക്കാം?',
 cap_en='Keep all sales leads in one place using a CRM. What factors matter when setting up a new system for your business?',
 cap_mg='Sales team-inte leads ellam oru sthalathu vekkan CRM sahayıkkum. Pudhiya system thudangumbol enthoke nokkanam?')

duo('crd079', 'sales_team', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് കാണാമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് കാണാമോ?'), ('V', 'V', 'ഷഹാനേ, എല്ലാ ലീഡ്സും ഓൺലൈൻ വേണം.'), ('A', 'A', 'ഫോൺ ചെയ്താൽ പോരെ?'), ('V', 'wide', 'കൃത്യം വിവരം കിട്ടില്ല.'), ('V', 'V', 'സിസ്റ്റം സെറ്റ് ചെയ്യാം.'), ('A', 'wide', 'ഇത് വളരെ സഹായം.')],
 'എവിടെയാണെങ്കിലും വിവരങ്ങൾ അറിയാം\nബിസിനസ് നിയന്ത്രിക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് വിവരങ്ങൾ എങ്ങനെ കാണാം? എല്ലാ ലീഡ്സും ഒരിടത്ത് ആക്കാൻ എന്ത് ചെയ്യണം?',
 cap_en='Manage your business back home from the Gulf. How do you keep track of all leads remotely?',
 cap_mg='Gulf-il irunnu nattile business vivarangal engane kaanam? Ellam oru sthalathakku.')

