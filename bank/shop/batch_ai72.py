# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd316', 'boutique', 'B', 'office', 'വെബ്സൈറ്റ് പണിയാൻ\nഎന്തുകൊണ്ടാണ് പലരും പല തുക പറയുന്നത്?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബുട്ടീക്കിന് വെബ്സൈറ്റ് ചെയ്യാൻ ഓരോ ഡെവലപ്പറും ഓരോ തുകയാണ് പറയുന്നത്.'), ('V', 'V', 'നേഹേ, അത് ആ സൈറ്റിൽ വേണ്ട ഫീച്ചറുകളും പേജുകളുടെ എണ്ണവും മാറുന്നത് കൊണ്ടാണ്.'), ('A', 'A', 'അതെങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'നിങ്ങൾക്ക് വെറും ഡിസ്പ്ലേ മതിയോ അതോ പേയ്മെന്റ് നടക്കണോ എന്നതൊക്കെ പ്രധാനമാണ്.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയ്ക്ക് വരുന്ന മാറ്റങ്ങളും ഇതിനെ ബാധിക്കും.'), ('A', 'wide', 'അപ്പോൾ വേണ്ട കാര്യങ്ങൾ കൃത്യമായി പറഞ്ഞാൽ ശരിയായ കണക്ക് അറിയാം അല്ലെ?')],
 'ഫീച്ചറുകൾ മാറുന്നതിനനുസരിച്ച്\nതുകയിൽ മാറ്റം വരാം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റിന്റെ ചിലവ് തീരുമാനിക്കുന്നത് അതിൽ നിങ്ങൾ ആവശ്യപ്പെടുന്ന സൗകര്യങ്ങളാണ്. എന്തൊക്കെ ഫീച്ചറുകൾ വേണമെന്ന് മുൻകൂട്ടി പ്ലാൻ ചെയ്യാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='The cost of building a website depends on the features and pages you need. Plan your requirements clearly before starting. Message us to learn more.',
 cap_mg='Website cost theerumanikkunnath athil ulla features aanu. Plan cheythu thudangoo. Kooduthal ariyan message cheyyoo.')

duo('spd317', 'nri_seller', 'B', 'gulfoffice', 'ഡൊമൈൻ പേര്\nനിങ്ങളുടെ മെയിൽ ഐഡിയിൽ തന്നെയാണോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ഷോപ്പിന് വെബ്സൈറ്റ് തുടങ്ങിയപ്പോൾ ഡെവലപ്പർ ആണ് ഡൊമൈൻ വാങ്ങിയത്.'), ('V', 'V', 'ഷഹാനേ, പക്ഷേ ആ ഡൊമൈൻ നിങ്ങളുടെ സ്വന്തം മെയിൽ ഐഡിയിൽ തന്നെയാണോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'അതിലിപ്പോ എന്താ ഇത്ര കാര്യം?'), ('V', 'wide', 'ഡൊമൈൻ മറ്റൊരാളുടെ പേരിലായാൽ പിന്നീട് സൈറ്റിന്റെ നിയന്ത്രണം കിട്ടാൻ ബുദ്ധിമുട്ടാകും.'), ('V', 'V', 'അതുകൊണ്ട് ഡൊമൈൻ ഐഡി എപ്പോഴും നിങ്ങളുടെ സ്വന്തം പേരിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, അത് ഉടനെ തന്നെ ചോദിച്ച് മനസ്സിലാക്കാം.')],
 'ഡൊമൈൻ എപ്പോഴും\nനിങ്ങളുടെ പേരിൽ തന്നെ വാങ്ങുക', topics.CTAS['shop'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റിന്റെ ഡൊമൈൻ പേര് നിങ്ങളുടെ സ്വന്തം ഇമെയിൽ വിലാസത്തിൽ തന്നെയാണെന്ന് ഉറപ്പുവരുത്തുക. ഇത് സൈറ്റിന്റെ പൂർണ്ണ നിയന്ത്രണം നിങ്ങൾക്ക് നൽകും. ഈ വിവരം മറ്റുള്ളവർക്കും ഷെയർ ചെയ്യൂ.',
 cap_en='Always ensure your website domain is registered under your own email ID. This gives you full control over your business site. Share this tip with others.',
 cap_mg='Domain eppozhum swantham peril thanne vaangan shradhikkanam. Control nile nirthan ithu sahayikkum. Share cheyyoo.')

duo('spd320', 'boutique', 'B', 'teashop', 'ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, പുതിയതായി ഒരു ഷോപ്പ് തുടങ്ങുമ്പോൾ വെബ്സൈറ്റ് വേണോ അതോ ആമസോൺ മതിയോ?'), ('V', 'V', 'അനൂ, സ്വന്തം ബ്രാൻഡ് വളർത്താൻ വെബ്സൈറ്റും, കൂടുതൽ കസ്റ്റമേഴ്സിനെ കിട്ടാൻ ആമസോണും നല്ലതാണ്.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ആമസോൺ പോലുള്ള മാർക്കറ്റ്പ്ലേസിൽ അവരുടെ നിയമങ്ങളും കമ്മീഷനും നൽകേണ്ടി വരും.'), ('V', 'V', 'സ്വന്തം സൈറ്റാകുമ്പോൾ കസ്റ്റമർ ഡാറ്റയും ബ്രാൻഡിംഗും നിങ്ങളുടെ നിയന്ത്രണത്തിലായിരിക്കും.'), ('A', 'wide', 'അപ്പോൾ ബിസിനസ് പ്ലാൻ അനുസരിച്ച് വേണം ഇത് തീരുമാനിക്കാൻ.')],
 'പുതിയതായി ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് മാർക്കറ്റ്പ്ലേസാണോ സ്വന്തം വെബ്സൈറ്റാണോ നല്ലതെന്ന് ഈ വീഡിയോ കണ്ട് മനസ്സിലാക്കാം. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Deciding between a marketplace and your own website is crucial for new businesses. Send this to a friend who is starting a shop.',
 cap_mg='Marketplace aano swantham website aano nallath? Puthiya shop thudangunna koottukaaranu ithu ayച്ചു kodukkoo.')
