# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd106', 'small_shop', 'B', 'shop', 'ആപ്പും വെബ്സൈറ്റും തമ്മിൽ\nഎന്താണ് പ്രധാന വ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർക്ക് സാധനങ്ങൾ വാങ്ങാൻ വെബ്സൈറ്റ് വേണോ ആപ്പ് വേണോ?'), ('V', 'V', 'ബിനൂ, സാധാരണ വെബ്സൈറ്റ് ബ്രൗസറിലാണ് തുറക്കുക. ആപ്പ് ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യണം.'), ('A', 'A', 'രണ്ടും കൂടി ഒന്നിച്ച് കിട്ടാൻ വഴി ഉണ്ടോ?'), ('V', 'wide', 'അതാണ് പിഡബ്ല്യുഎ അല്ലെങ്കിൽ പ്രോഗ്രസീവ് വെബ് ആപ്പ്.'), ('V', 'V', 'ഇത് ബ്രൗസറിൽ തുറക്കാം, വേണമെങ്കിൽ ഫോൺ സ്ക്രീനിലേക്ക് ആപ്പ് പോലെ മാറ്റാം.'), ('A', 'wide', 'എന്നാൽ അത് നല്ല ഓപ്ഷൻ ആണല്ലോ!')],
 'വെബ്സൈറ്റും ആപ്പും\nഒന്നിൽത്തന്നെ അറിയൂ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റും ഫോൺ ആപ്പും തമ്മിലുള്ള പ്രധാന വ്യത്യാസം മനസ്സിലാക്കൂ. പ്രോഗ്രസീവ് വെബ് ആപ്പ് എങ്ങനെ സഹായിക്കും എന്ന് അറിയാം. നിങ്ങളുടെ കടയ്ക്ക് ഏതാണ് അനുയോജ്യം?',
 cap_en='Understand the main difference between a website and a mobile app. Learn how PWA brings both together for your online shop. Which one fits your business?',
 cap_mg='Website-um app-um thammilulla vyathyaasam ariyu. Progressive web app engane sahayeekkum enn nokku. Ninkalude shop-inu edhaanu nalladhu?')

duo('pwd110', 'small_shop', 'B', 'home', 'പിഡബ്ല്യുഎ ഉണ്ടാക്കാൻ\nഎന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'അരുണേ, നമ്മുടെ കടയ്ക്ക് ഒരു പിഡബ്ല്യുഎ ചെയ്യുമ്പോൾ എന്താണ് ആദ്യമായി ചോദിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, എത്ര സ്ക്രീനുകൾ വേണം, എന്തൊക്കെ ഫീച്ചറുകൾ വേണം എന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'അതാണോ ചെലവും സമയവും നിശ്ചയിക്കുന്നത്?'), ('V', 'wide', 'അതെ, ആവശ്യമായ സൗകര്യങ്ങളാണ് ഇത് പൂർത്തിയാക്കാനുള്ള സമയം തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ബ്രൗസർ സപ്പോർട്ടും ഡിസൈൻ ശൈലിയും മുൻകൂട്ടി സംസാരിക്കണം.'), ('A', 'wide', 'കാര്യങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാം!')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു നൽകൂ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പിഡബ്ല്യുഎ വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം എന്ന് അറിയൂ. ഫീച്ചറുകളാണ് സമയവും അധ്വാനവും തീരുമാനിക്കുന്നത്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു നൽകൂ.',
 cap_en='Planning to convert your website into a PWA? Understand what determines the project requirements and timeline. Send this to a friend starting a shop.',
 cap_mg='PWA website cheyyum munpu enthellam sredheekkanam enn ariyu. Features aane time-um effort-um theerumanikkunnadhu. Puthiya shop thudangunna koottukaaranu idh ayachu nalkuu.')

duo('pwt111', 'startup', 'A', 'gulfoffice', '3 കാര്യം: പിഡബ്ല്യുഎ\nതിരഞ്ഞെടുക്കും മുൻപ് അറിയാൻ', [('A', 'wide', 'ആസിഫേ, ടെക് സ്റ്റാർട്ടപ്പിന് പിഡബ്ല്യുഎ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യം എന്തൊക്കെയാണ്?'), ('V', 'V', 'ഷഹാനേ, ഒന്ന്: സിംഗിൾ കോഡ് വഴി ആൻഡ്രോയിഡിലും ഐഫോണിലും പ്രവർത്തിക്കും.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്: പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ വേഗത്തിൽ യൂസറിലേക്ക് എത്തും.'), ('V', 'V', 'മൂന്ന്: ക്യാമറ പോലെ ഹെവി ഫീച്ചർ ആവശ്യമില്ലെങ്കിൽ ഇതാണ് ഏറ്റവും അനുയോജ്യം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഓർത്തുവെക്കാം!')],
 'തുടങ്ങും മുൻപ് 3 കാര്യങ്ങൾ\nവ്യക്തമായി മനസ്സിലാക്കൂ', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='പിഡബ്ല്യുഎ തിരഞ്ഞെടുക്കും മുൻപ് ഓർക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് ബിസിനസിന് ഏത് സാങ്കേതികവിദ്യയാണ് ചേരുക? സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='3 essential things to know before choosing a Progressive Web App for your business. Find out if PWA suits your startup. What are your thoughts?',
 cap_mg='PWA thiranjeduokkum munpu ariyenda 3 karyangal. Ninkalude startup-inu edhaanu nalladhu? Doubts chodhikku.')

