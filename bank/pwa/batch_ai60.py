# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd250', 'restaurant', 'B', 'cafe', 'Play Store ഇല്ലാതെ ആപ്പ് ലഭിക്കുമോ?', [('A', 'wide', 'റോഷാ, പ്ലേ സ്റ്റോറിൽ കയറാതെ കസ്റ്റമേഴ്സിന് ആപ്പ് ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, പറ്റും, പിഡബ്ല്യുഎ വെബ്സൈറ്റ് വഴി ഫോൺ സ്ക്രീനിലേക്ക് നേരിട്ട് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'മെനു കാണാൻ സ്റ്റോർ ഡൗൺലോഡ് വേണ്ട എന്ന് സാരം!'), ('V', 'wide', 'അതെ, ആപ്പ് സ്റ്റോർ ലിങ്ക് അയക്കുന്നതിന് പകരം വെബ്സൈറ്റ് ലിങ്ക് കൊടുത്താൽ മതി.'), ('V', 'V', 'ഒരു തവണ ചേർത്താൽ ഫോൺ സ്ക്രീനിൽ നിന്ന് ആപ്പ് പോലെ തുറക്കാം.'), ('A', 'wide', 'റെസ്റ്റോറന്റ് മെനു കാണിക്കാൻ ഇത് വളരെ എളുപ്പമാണ്.')],
 'സ്റ്റോറുകൾ ഇല്ലാതെ\nനേരിട്ട് ഇൻസ്റ്റാൾ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='കസ്റ്റമേഴ്സ് ആപ്പ് ഡൗൺലോഡ് ചെയ്യാൻ മടിക്കേണ്ടതില്ല. ബ്രൗസറിൽ നിന്നും നേരിട്ട് സ്ക്രീനിലേക്ക് ഇൻസ്റ്റാൾ ചെയ്യാൻ പിഡബ്ല്യുഎ സഹായിക്കും. ഇത് നിങ്ങളുടെ റസ്റ്റോറന്റിന് ഉപകാരപ്പെടില്ലേ?',
 cap_en='Skip the app store download friction for your customers. PWAs allow instant home-screen install straight from the mobile browser. Would this speed up your menu orders?',
 cap_mg='Play Store download illaathe app pole install cheyyaam. Browser-il ninnum direct aayi phone screen-ilekk maattaam. Ningaludeya restaurant-nu ithu useful aaville?')

duo('pwd254', 'service_business', 'B', 'hotellobby', 'വെബ്സൈറ്റ് പ്ലാനിങ് എങ്ങനെ നടത്തണം?', [('A', 'wide', 'ജെയ്സൺ, സർവീസ് ബിസിനസിന് വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, ആദ്യമേ ആവശ്യങ്ങൾ തിട്ടപ്പെടുത്തണം, സവിശേഷതകൾ അനുസരിച്ചാണ് ചെലവ്.'), ('A', 'A', 'ഏതൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('V', 'wide', 'പേജുകളുടെ എണ്ണവും ഫോൺ സൗകര്യങ്ങളുമാണ് നിർമ്മാണ സമയം തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'തുടങ്ങുന്നതിന് മുൻപ് എന്തൊക്കെ ഫീച്ചറുകൾ വേണമെന്ന് തീരുമാനിക്കണം.'), ('A', 'wide', 'ഡെവലപ്പറോടു ചോദിക്കേണ്ട കാര്യങ്ങൾ വ്യക്തമായി.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്ത്\nനിർമ്മാണം തുടങ്ങൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ നിരക്കുകളും സമയവും തീരുമാനിക്കുന്നത് ആവശ്യങ്ങളും ഫീച്ചറുകളുമാണ്. നിർമ്മാണം തുടങ്ങുന്നതിന് മുൻപ് ആവശ്യങ്ങൾ വ്യക്തമായി പ്ലാൻ ചെയ്യണം. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Proper planning defines your web application timelines and scope. Always list out required features and screens before starting development. Need help planning your site?',
 cap_mg='Website planning engane venam? Scope-um features-um anusarിച്ചാണ് time-um expense-um maarunnath. Direct aayi chodikkaam.')

