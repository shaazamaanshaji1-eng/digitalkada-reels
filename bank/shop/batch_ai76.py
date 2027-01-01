# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd330', 'nri_seller', 'A', 'gulfoffice', 'പേയ്മെന്റ് ഗേറ്റ്\u200bവേ വഴി\nപണം എങ്ങനെ വരും?', [('A', 'wide', 'ആസിഫേ, വെബ്സൈറ്റിലെ പേയ്മെന്റ് ഗേറ്റ്\u200bവേ പ്രവർത്തനം എങ്ങനെയാണെന്ന് അറിയാമോ?'), ('V', 'V', 'ഷഹാനേ, കസ്റ്റമർ യു.പി.ഐ വഴിയോ കാർഡ് വഴിയോ പണം അടച്ചാൽ ബാങ്കിലെത്തും.'), ('A', 'A', 'ഇതിന് എതെങ്കിലും രേഖകൾ നൽകേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ, കമ്പനിയുടെ കെ.വൈ.സി രേഖകൾ നൽകി അക്കൗണ്ട് ആക്ടീവ് ആക്കണം.'), ('V', 'V', 'ഓരോ ഇടപാടിനും ചെറിയൊരു നിശ്ചിത ശതമാനം സർവീസ് നിരക്ക് അവർ ഈടാക്കും.'), ('A', 'wide', 'കാര്യങ്ങൾ വ്യക്തമായി, ഇനി ധൈര്യമായി സെറ്റപ്പ് ചെയ്യാം.')],
 'സുരക്ഷിത പണമിടപാടിന്\nപേയ്മെന്റ് ഗേറ്റ്\u200bവേ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ബിസിനസ്സിൽ പേയ്മെന്റ് ഗേറ്റ്\u200bവേ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് അറിയുക. സുരക്ഷിതമായി പണം സ്വീകരിക്കാൻ കെ.വൈ.സി നിർബന്ധമാണ്. എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Learn how payment gateways handle transactions for online stores. Proper KYC is mandatory for receiving funds securely. Do you have any doubts?',
 cap_mg='Online business-il payment gateway engane pravarthikkunnu ennariyuka. Surakshithamaayi panam sweekarikkaan KYC nirbandhamaanu. Enthengilum samshayamundo?')

duo('spd331', 'handmade_seller', 'B', 'home', 'ഓൺലൈൻ ഓർഡറുകൾ ഡെലിവറി\nചെയ്യുന്നത് എങ്ങനെയാണ്?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ സൈറ്റിൽ വരുന്ന ഓർഡറുകൾ എങ്ങനെ അയക്കും?'), ('V', 'V', 'സ്നേഹേ, ഡെലിവറി അല്ലെങ്കിൽ ഷിപ്പിങ് പാർട്നർമാരുമായി മുൻകൂട്ടി ധാരണ ഉണ്ടാക്കണം.'), ('A', 'A', 'പ്രോഡക്ട് തിരികെ അയച്ചാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'വെബ്സൈറ്റിൽ കൃത്യമായ റിട്ടേൺ പോളിസി വ്യക്തമായി എഴുതി വെക്കണം.'), ('V', 'V', 'ഓർഡർ കിട്ടുമ്പോൾ ഉപഭോക്താവിന് നോട്ടിഫിക്കേഷൻ അയക്കാനും സംവിധാനം വേണം.'), ('A', 'wide', 'എന്നാൽ ഷിപ്പിങ് കാര്യങ്ങൾ ഇന്നുതന്നെ പ്ലാൻ ചെയ്യാം.')],
 'കൃത്യമായ ഷിപ്പിങ്\nസംതൃപ്തരായ ഉപഭോക്താക്കൾ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറിയും റിട്ടേൺ പോളിസികളും എങ്ങനെ കൃത്യമായി മാനേജ് ചെയ്യാം. ഓർഡർ നോട്ടിഫിക്കേഷനുകൾ കസ്റ്റമർ സംതൃപ്തി കൂട്ടും. ഈ പോസ്റ്റ് ഉപകാരപ്പെട്ടോ?',
 cap_en='How to manage deliveries and return policies smoothly for your online store. Automated order updates improve trust. Did you find this helpful?',
 cap_mg='Online shop-ile delivery-yum return policy-kalum engane krithyamaayi manage cheyyaam. Order notification-kal customer samthrupthi koattum. Ee post upakarappatto?')

duo('spd332', 'home_baker', 'B', 'canteen', 'ഹോം ബേക്കറിക്ക് വെബ്സൈറ്റ്\nആവശ്യമുണ്ടോ ബിസിനസിൽ?', [('A', 'wide', 'അമലേ, ചെറിയ ഹോം ബേക്കറി ബിസിനസിന് സ്വന്തമായി വെബ്സൈറ്റ് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ആതിരേ, ഓർഡറുകൾ വർദ്ധിക്കുമ്പോൾ സ്റ്റോക്കും ഓർഡറുകളും മാനേജ് ചെയ്യാൻ സൈറ്റ് സഹായിക്കും.'), ('A', 'A', 'ദിവസവും ഓർഡർ നോക്കാൻ ആളില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ദിവസേന സ്റ്റോക്കും ഓർഡറുകളും ആര് കൈകാര്യം ചെയ്യുമെന്ന് മുൻകൂട്ടി തീരുമാനിക്കണം.'), ('V', 'V', 'ഓർഡർ നോട്ടിഫിക്കേഷൻ വഴി കാര്യങ്ങൾ എളുപ്പത്തിൽ അറിയാനും സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ബിസിനസ് വളരുന്നതിനനുസരിച്ച് വെബ്സൈറ്റ് ചെയ്യാം.')],
 'വളരുന്ന ബിസിനസിന്\nഡിജിറ്റൽ വെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഹോം ബേക്കറികൾക്കും ചെറുകിട ബിസിനസ്സുകൾക്കും ഓൺലൈൻ സൈറ്റ് എന്ന് വേണമെന്ന് മനസ്സിലാക്കാം. ദിവസേനയുള്ള ഓർഡറുകൾ കൈകാര്യം ചെയ്യൽ എളുപ്പമാക്കൂ. നിങ്ങളുടെ അഭിപ്രായം പറയൂ?',
 cap_en='Understand when home bakers and small businesses actually need a dedicated online store. Streamline daily order management easily. What are your thoughts?',
 cap_mg='Home bakeries-kum cherukida business-ukalkkum online site ennu venamennu manassilaakkaam. Divasena yulla order-kal kaakaaryam cheyyal eluppamaakkoo. Ningalude abhiprayam parayoo?')

duo('spd333', 'boutique', 'B', 'teashop', 'ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ\nഇത് തീർച്ചയായും അറിയണം', [('A', 'wide', 'വിഷ്ണൂ, ഒരു ഓൺലൈൻ കട തുടങ്ങും മുൻപ് എന്തൊക്കെ കാര്യങ്ങൾ ചോദിക്കണം?'), ('V', 'V', 'അനൂ, ഡിസൈനും ഫീച്ചറുകളും ഹോസ്റ്റിങ് രീതിയുമാണ് തുക തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'എല്ലാ വെബ്സൈറ്റിനും ഒരേ തുകയാണോ വരുന്നത്?'), ('V', 'wide', 'അല്ല, പേജുകളുടെ എണ്ണവും ആവശ്യമുള്ള സൗകര്യങ്ങളും അനുസരിച്ച് മാറ്റം വരും.'), ('V', 'V', 'ഓരോ പ്രോജക്ടിനും ആവശ്യങ്ങൾക്കനുസരിച്ച് സമയവും തുകയും വ്യത്യാസപ്പെടും.'), ('A', 'wide', 'ആവശ്യങ്ങൾ വ്യക്തമാക്കി മാത്രം ഇനി വെബ്സൈറ്റ് പ്ലാൻ ചെയ്യാം.')],
 'കട തുടങ്ങുന്ന കൂട്ടുകാരന്\nഈ വിവരങ്ങൾ അയച്ചുകൊടുക്കൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ കട ആരംഭിക്കാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ. വെബ്സൈറ്റിന്റെ ഫീച്ചറുകളും ആവശ്യങ്ങളും അറിയാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ നിങ്ങളുടെ ആ സുഹൃത്തിന് അയച്ചു നൽകൂ?',
 cap_en='Send this video to a friend who is planning to start an online shop. Help them understand what determines website requirements and features. Send this to that friend?',
 cap_mg='Online kada aarambhikkaan aagrahikkunna ningalude koottukaaranu ee video share cheyyoo. Website-inte features-um aavashyangalum ariyaan ithu sahaayikkum. Ee video ningalude aa suhruthinu ayachu nalkoo?')

