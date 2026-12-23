# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd137', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീമിന് എല്ലാ ലീഡ്സും ഒരിടത്ത്', [('A', 'wide', 'രാഹുലേ, ടീമിലെ ഓരോരുത്തരും പലയിടത്താണ് ഡാറ്റ വെക്കുന്നത്. എല്ലാം ഒന്നിച്ച് കാണാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, ഒരു കോമൺ സിആർഎം വഴി എല്ലാവർക്കും ലീഡ്സ് മാനേജ് ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ ഓരോരുത്തരുടെയും പെർഫോമൻസ് അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, ആര് എത്ര കോൾ ചെയ്തു എന്നും എത്ര പേർ സാധനം വാങ്ങി എന്നും കാണാം.'), ('V', 'V', 'കൂടാതെ ടീം മെമ്പർ മാറിയാലും അവരുടെ ഡാറ്റ ബിസിനസ്സിൽ തന്നെ നിലനിൽക്കും.'), ('A', 'wide', 'ഇത് ടീമിനെ മാനേജ് ചെയ്യാൻ വലിയ ഉപകാരമായിരിക്കും.')],
 'ടീം വർക്ക് മെച്ചപ്പെടുത്താൻ\nസിസ്റ്റം അത്യാവശ്യം', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിനെ കൃത്യമായി മാനേജ് ചെയ്യാൻ ഒരു സിസ്റ്റം ആവശ്യമാണ്. എല്ലാവരുടെയും ലീഡ്സ് ഒരിടത്ത് കാണാൻ ഇത് സഹായിക്കും. കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ശ്രദ്ധിക്കുക.',
 cap_en='Manage your sales team effectively with a centralized system. Track all leads in one place and improve productivity. Important for Kerala business owners.',
 cap_mg='Sales teamine krithyamayi manage cheyyaan oru system aavashyamannu. Ellavarudeyum leads oridathu kaanan ithu sahayikkum. Kerala business owners sradhikkuka.')

duo('crd140', 'trader', 'A', 'shop', 'കസ്റ്റമർ ഹിസ്റ്ററി പെട്ടെന്ന് കാണണോ?', [('A', 'wide', 'സുരേഷേ, ഒരു കസ്റ്റമർ വിളിക്കുമ്പോൾ അവർ മുൻപ് എന്താണ് ചോദിച്ചത് എന്ന് മറന്നു പോകുന്നു.'), ('V', 'V', 'ബിനൂ, ഒരു സിആർഎം ഉണ്ടെങ്കിൽ ഫോൺ നമ്പർ അടിച്ചാൽ അവരുടെ മുഴുവൻ ഹിസ്റ്ററിയും വരും.'), ('A', 'A', 'അത് കൊള്ളാമല്ലോ, പഴയ നോട്ടുകൾ ഒന്നും തപ്പേണ്ടി വരില്ലല്ലോ.'), ('V', 'wide', 'അതെ, അവർക്ക് നമ്മൾ കൊടുത്ത കൊട്ടേഷൻ വരെ അതിൽ ലിങ്ക് ചെയ്യാൻ പറ്റും.'), ('V', 'V', 'ഇത് കസ്റ്റമർക്ക് നമ്മളിലുള്ള വിശ്വാസം കൂട്ടാനും ബിസിനസ് വളർത്താനും സഹായിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാം സിസ്റ്റത്തിൽ നോട്ട് ചെയ്തു വെക്കാം.')],
 'കസ്റ്റമർ വിവരങ്ങൾ\nവിരൽത്തുമ്പിൽ', topics.CTAS['crm'][0], theme='new',
 cap_ml='ട്രേഡിംഗ് ബിസിനസ്സിൽ പഴയ കസ്റ്റമർ വിവരങ്ങൾ പെട്ടെന്ന് കണ്ടെത്താൻ സിആർഎം സഹായിക്കും. കസ്റ്റമർ സർവീസ് മെച്ചപ്പെടുത്താൻ ഇത് അത്യാവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടുക.',
 cap_en='A CRM helps you quickly find old customer information in your trading business. Essential for improving customer service. Contact for more info.',
 cap_mg='Trading businessil pazhaya customer vivarangal pettannu kandethaan CRM sahayikkum. Customer service mechappeduthaan ithu athyavashyamannu. Kooduthal vivarangalkku bandhappeduka.')
