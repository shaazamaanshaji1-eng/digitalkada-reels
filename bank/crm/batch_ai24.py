# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd104', 'trader', 'A', 'shop', 'എക്സൽ ഷീറ്റിൽ ലീഡ്സ് വെച്ചാൽ\nഎന്താണ് പ്രശ്നം?', [('A', 'wide', 'സുരേഷേ, ഞാൻ കസ്റ്റമർ വിവരങ്ങളെല്ലാം എക്സൽ ഷീറ്റിലാണ് സൂക്ഷിക്കുന്നത്, അതിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'ബിനൂ, എക്സലിൽ ഡാറ്റ ഉണ്ടാകും, പക്ഷെ ടീം അംഗങ്ങൾ തമ്മിൽ ഇത് കൃത്യമായി പങ്കിടാൻ പ്രയാസമാണ്.'), ('A', 'A', 'അത് ശരിയാണ്, ഒരേ കസ്റ്റമറെ തന്നെ രണ്ടുപേർ വിളിക്കുന്ന സാഹചര്യം ഉണ്ടായിട്ടുണ്ട്.'), ('V', 'wide', 'സിആർഎം ആണെങ്കിൽ ഓരോ സ്റ്റാഫും എന്ത് സംസാരിച്ചു എന്ന നോട്ട്സ് എല്ലാവർക്കും കാണാം.'), ('V', 'V', 'സ്ഥാപനത്തിലെ സ്റ്റാഫ് മാറിയാലും പഴയ വിവരങ്ങൾ ഒന്നും നഷ്ടപ്പെടാതെ അവിടെ തന്നെ ഉണ്ടാകും.'), ('A', 'wide', 'ഡാറ്റ സുരക്ഷിതമായി ഒരിടത്ത് ഇരിക്കാൻ സിആർഎം തന്നെയാണ് നല്ലത് അല്ലെ?')],
 'എക്സൽ ഷീറ്റിനേക്കാൾ\nസുരക്ഷിതം സിആർഎം', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ബിസിനസ് ലീഡുകൾ എക്സൽ ഷീറ്റിൽ സൂക്ഷിക്കുമ്പോൾ ഉണ്ടാകുന്ന പരിമിതികൾ തിരിച്ചറിയൂ. ഒരു സിആർഎം സിസ്റ്റത്തിലേക്ക് മാറേണ്ട സമയം ആയോ? കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടൂ.',
 cap_en='Understand the limitations of using Excel sheets for business leads. Is it time to switch to a CRM? Contact us for more details.',
 cap_mg='Business leads Excel sheetil sookshikkumpol ulla prashnangal thirichariyoo. Oru CRM systemilekke marano? Kooduthal vivarangalkkayi bandhappeduu.')

duo('crd107', 'education_agent', 'B', 'classroom', 'സിആർഎം എടുക്കുമ്പോൾ\nഎന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'ആദർശേ, വിദേശ പഠനത്തിനായുള്ള എൻക്വയറികൾ മാനേജ് ചെയ്യാൻ ഒരു സിആർഎം നോക്കുകയാണ്. എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, പ്രധാനമായും അത് നിങ്ങളുടെ ആവശ്യത്തിന് അനുസരിച്ച് മാറ്റം വരുത്താൻ പറ്റുന്നതാണോ എന്ന് നോക്കണം.'), ('A', 'A', 'എല്ലാ ഫീച്ചറുകളും എനിക്ക് ആവശ്യമുണ്ടാകുമോ?'), ('V', 'wide', 'ഇല്ല. ബിസിനസ്സിന്റെ സ്വഭാവം അനുസരിച്ചാണ് ഫീച്ചറുകളും ഹോസ്റ്റിംഗ് രീതികളും തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'നിങ്ങളുടെ ടീമിന് ഉപയോഗിക്കാൻ എളുപ്പമുള്ള ലളിതമായ ഒരു സിസ്റ്റം തിരഞ്ഞെടുക്കുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ശരിയാണ്, സങ്കീർണ്ണമായ ഫീച്ചറുകളേക്കാൾ ഉപയോഗിക്കാൻ എളുപ്പമുള്ളതാണ് എനിക്ക് വേണ്ടത്.')],
 'ആവശ്യത്തിന് അനുസരിച്ചുള്ള\nസിസ്റ്റം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായ സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ലളിതമായ സിസ്റ്റമാണോ നിങ്ങൾക്ക് വേണ്ടത്? കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Things to consider when choosing a CRM suitable for your business. Do you need a simple system? Message us to learn more.',
 cap_mg='Ningalude businessinu anuyojyamaya CRM thiranjedukkumpol sradhikkenda karyangal. Lalithamaya system aano ningalkku vendath? Kooduthal ariyan message cheyyu.')

duo('crd108', 'trader', 'B', 'shop', 'കസ്റ്റമർ വിവരങ്ങൾ ഇനി\nഒറ്റ ക്ലിക്കിൽ', [('A', 'wide', 'സുരേഷേ, ഒരു പഴയ കസ്റ്റമർ വിളിച്ചാൽ അവരുടെ പഴയ ഓർഡർ വിവരങ്ങൾ പെട്ടെന്ന് കിട്ടാൻ എന്താണ് വഴി?'), ('V', 'V', 'ബിനൂ, സിആർഎം സെർച്ച് ബാറിൽ അവരുടെ പേരോ നമ്പറോ അടിച്ചാൽ എല്ലാ വിവരങ്ങളും വരും.'), ('A', 'A', 'അവർക്ക് മുമ്പ് കൊടുത്ത കൊട്ടേഷൻ വരെ കാണാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും. പഴയ നോട്ട്സുകളും ഫയലുകളും എല്ലാം ഒരിടത്ത് തന്നെ സേവ് ചെയ്ത് വെക്കാം.'), ('V', 'V', 'ഇത് കസ്റ്റമർക്ക് മികച്ച സർവീസ് നൽകാൻ നിങ്ങളെ സഹായിക്കും.'), ('A', 'wide', 'ഇനി ഓരോ ഫയലായി തപ്പി സമയം കളയേണ്ടി വരില്ലല്ലോ, ഇത് കൊള്ളാം.')],
 'വിവരങ്ങൾ വിരൽത്തുമ്പിൽ\nസമയം ലാഭിക്കാം', topics.CTAS['crm'][0], theme='new',
 cap_ml='കസ്റ്റമർ വിവരങ്ങൾ പെട്ടെന്ന് കണ്ടെത്താൻ ബുദ്ധിമുട്ടുന്നുണ്ടോ? ഒരു സിആർഎം സിസ്റ്റം നിങ്ങളുടെ ജോലി എളുപ്പമാക്കും. ഈ വീഡിയോ ഉപകാരപ്പെട്ടോ?',
 cap_en='Struggling to find customer details quickly? A CRM system can make your work easier. Was this video helpful?',
 cap_mg='Customer vivarangal pettannu kandethan budhimuttundo? Oru CRM system ningalude joli eluppakkum. Ee video upakarappetto?')

