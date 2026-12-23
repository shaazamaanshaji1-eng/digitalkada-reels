# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd147', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീമിന് സിആർഎം വേണോ?', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീമിന്റെ ലീഡ്സ് ഒരിടത്തല്ല.'), ('V', 'V', 'നേഹേ, എല്ലാ ലീഡും ഒരിടത്ത് കാണണം.'), ('A', 'A', 'സ്റ്റാഫ് മാറുമ്പോൾ വിവരങ്ങൾ കിട്ടുമോ?'), ('V', 'wide', 'സ്റ്റാഫ് മാറിയാലും ഡാറ്റ നഷ്ടപ്പെടില്ല.'), ('V', 'V', 'ഫോള്ളോ അപ്പ് തീയതിയും നോട്സും കാണാം.'), ('A', 'wide', 'ഇത് സിആർഎം വഴി ചെയ്യാൻ നോക്കാം.')],
 'എല്ലാ ലീഡുകളും\nഒരിടത്ത് സൂക്ഷിക്കുക', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിന് സിആർഎം ഉപയോഗിക്കുന്നത് എങ്ങനെ എന്ന് നോക്കാം. എല്ലാ ലീഡുകളും ഒരിടത്ത് സൂക്ഷിക്കാൻ ഇത് സഹായിക്കും. സ്റ്റാഫ് മാറുമ്പോൾ ഡാറ്റ നഷ്ടപ്പെടാതെ സൂക്ഷിക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?',
 cap_en='Learn how a CRM helps your sales team manage leads in one place. Keep customer data safe even when staff change. How do you track your daily follow-ups?',
 cap_mg='Sales teaminu CRM engane upayogikkam ennu nokkam. Ella leadum oridathu sookshikkan ithu sahayamakkum. Staff marumbol data nashtappadathe sookshikkan enthu cheyyanam?')
