# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd298', 'spices_export', 'B', 'office', 'ഓൺലൈൻ വിൽപനയ്ക്ക് പേയ്മെന്റ്\nഗേറ്റ്\u200cവേ എങ്ങനെ സെറ്റ് ചെയ്യാം?', [('A', 'wide', 'രാഹുലേ, എന്റെ എക്സ്പോർട്ട് ബിസിനസിന് ഓൺലൈൻ പേയ്മെന്റ് സ്വീകരിക്കാൻ എന്ത് വേണം?'), ('V', 'V', 'നേഹേ, അതിനായി ഒരു പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റ് ചെയ്യണം.'), ('A', 'A', 'അതിന് എന്തൊക്കെ രേഖകളാണ് നൽകേണ്ടി വരിക?'), ('V', 'wide', 'കെ വൈ സി പൂർത്തിയാക്കാൻ ബാങ്ക് വിവരങ്ങളും ബിസിനസ് രേഖകളും നൽകണം.'), ('V', 'V', 'ഓരോ ഇടപാടിനും അവർ നിശ്ചിത തുക ഈടാക്കും എന്നതും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എന്നാൽ ഉടനെ തന്നെ അതിന് വേണ്ട കാര്യങ്ങൾ ചെയ്യാം.')],
 'ബിസിനസ് രേഖകൾ നൽകി\nപേയ്മെന്റ് ഗേറ്റ്\u200cവേ തുടങ്ങാം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്നവർക്ക് പേയ്മെന്റ് സ്വീകരിക്കാൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എങ്ങനെ സഹായിക്കുന്നു? ഇതിനായി വേണ്ട കാര്യങ്ങൾ എന്തൊക്കെ? കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='How does a payment gateway help online businesses accept payments? Learn the requirements. Message us to know more.',
 cap_mg='Online business-il payment sweekarikkan payment gateway engane sahikkum? Ariyendathokke. Kooduthal ariyan message cheyyu.')

duo('spd299', 'home_baker', 'A', 'home', 'ഓർഡറുകൾ എടുക്കാൻ വെബ്സൈറ്റ്\nവേണോ അതോ വാട്സാപ്പ് മതിയോ?', [('A', 'wide', 'അരുണേ, ഞാൻ കേക്ക് ഓർഡറുകൾ എടുക്കുന്നത് വാട്സാപ്പിലാണ്, വെബ്സൈറ്റ് ആവശ്യമുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ഓർഡറുകൾ കൂടുമ്പോൾ അത് മാനേജ് ചെയ്യാൻ വെബ്സൈറ്റ് ആണ് എളുപ്പം.'), ('A', 'A', 'വാട്സാപ്പിൽ മെസ്സേജ് അയക്കുന്നത് കസ്റ്റമേഴ്സിന് എളുപ്പമല്ലേ?'), ('V', 'wide', 'അതെ, പക്ഷെ സ്റ്റോക്ക് നോക്കാനും പേയ്മെന്റ് എടുക്കാനും സൈറ്റ് സഹായിക്കും.'), ('V', 'V', 'ഓർഡർ കൺഫർമേഷൻ മെസ്സേജുകൾ ഓട്ടോമാറ്റിക് ആയി അയക്കാനും സാധിക്കും.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണല്ലോ, സമയം ഒരുപാട് ലാഭിക്കാം.')],
 'കൂടുതൽ ഓർഡറുകൾ എളുപ്പത്തിൽ\nമാനേജ് ചെയ്യാൻ വെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഹോം ബേക്കർമാർക്ക് അവരുടെ ബിസിനസ് കൂടുതൽ എളുപ്പമാക്കാൻ വെബ്സൈറ്റ് എങ്ങനെ സഹായിക്കും? ഓർഡറുകൾ കൃത്യമായി മാനേജ് ചെയ്യാനുള്ള വഴികൾ. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='How a website helps home bakers manage orders efficiently. Automate your order process. Share this video.',
 cap_mg='Home bakers-nu orders eluppathil manage cheyyan website engane sahayikkum? Ee video share cheyyu.')

duo('spd300', 'nri_seller', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പ്\nഓൺലൈനായി നടത്താമോ?', [('A', 'wide', 'ആസിഫേ, ഞാൻ ഗൾഫിലാണ്, നാട്ടിലെ എന്റെ ഷോപ്പ് ഓൺലൈൻ ആക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, ഒരു ഓൺലൈൻ സ്റ്റോർ ഉണ്ടെങ്കിൽ എവിടെയിരുന്നും നിയന്ത്രിക്കാം.'), ('A', 'A', 'പക്ഷെ ഡെലിവറി ഒക്കെ ആര് നോക്കും?'), ('V', 'wide', 'ഡെലിവറി പാർട്ണർമാരെ ഏൽപ്പിച്ചാൽ അവർ വീട്ടിലെത്തി സാധനങ്ങൾ എടുക്കും.'), ('V', 'V', 'സ്റ്റോക്കും ഓർഡറുകളും നിങ്ങൾക്ക് ഫോണിലൂടെ തന്നെ കാണാൻ സാധിക്കും.'), ('A', 'wide', 'ഇത് കൊള്ളാമല്ലോ, എനിക്ക് നാട്ടിൽ വരാതെ തന്നെ ബിസിനസ് നോക്കാം.')],
 'ലോകത്ത് എവിടെയിരുന്നും\nനിങ്ങളുടെ കട നിയന്ത്രിക്കാം', topics.CTAS['shop'][0], theme='new',
 cap_ml='പ്രവാസികൾക്ക് നാട്ടിലെ ബിസിനസ് ഓൺലൈനായി കൊണ്ടുപോകാൻ സാധിക്കുമോ? ഡെലിവറിയും സ്റ്റോക്കും എങ്ങനെ മാനേജ് ചെയ്യാം? കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Can NRIs manage their business in Kerala online? Learn about delivery and stock management. Message us for details.',
 cap_mg='Pravasikal-kku nattile business online-ayi nadathamo? Delivery-um stock-um engane manage cheyyam? Message cheyyu.')

duo('spd301', 'handmade_seller', 'B', 'shop', 'ഷോപ്പിഫൈ വേണോ അതോ\nസ്വന്തം വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'സുരേഷേ, കൈകൊണ്ടുണ്ടാക്കുന്ന സാധനങ്ങൾ വിൽക്കാൻ ഏത് പ്ലാറ്റ്ഫോമാണ് നല്ലത്?'), ('V', 'V', 'ബിനൂ, നിങ്ങളുടെ ബ്രാൻഡ് വളർത്താനാണെങ്കിൽ സ്വന്തം വെബ്സൈറ്റ് തന്നെയാണ് നല്ലത്.'), ('A', 'A', 'മറ്റു പ്ലാറ്റ്ഫോമുകളിൽ വിൽക്കുന്നതിനേക്കാൾ ഗുണം ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, കസ്റ്റമർ ഡാറ്റ നിങ്ങളുടെ കൈവശം ഇരിക്കും, കമ്മീഷനും കുറവായിരിക്കും.'), ('V', 'V', 'നിങ്ങളുടെ നിയമങ്ങൾക്കനുസരിച്ച് ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാം.'), ('A', 'wide', 'അത് ശരിയാണ്, സ്വന്തം ബ്രാൻഡ് ഉണ്ടാക്കുന്നത് തന്നെയാണ് നല്ലത്.')],
 'സ്വന്തം ബ്രാൻഡ് വളർത്താൻ\nസ്വന്തം വെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾ വിൽക്കാൻ ഏത് പ്ലാറ്റ്ഫോം തിരഞ്ഞെടുക്കണം? സ്വന്തം വെബ്സൈറ്റ് കൊണ്ടുള്ള ഗുണങ്ങൾ എന്തൊക്കെ? ഈ വീഡിയോ സേവ് ചെയ്യൂ.',
 cap_en='Which platform is best for selling your products? Advantages of having your own website. Save this video.',
 cap_mg='Product-ukal vilkkan ethu platform venam? Swantham website kondulla gunangal. Ee video save cheyyu.')

