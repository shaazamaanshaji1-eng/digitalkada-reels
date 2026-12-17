# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd138', 'boutique', 'A', 'office', 'ഇൻസ്റ്റഗ്രാം വഴിയുള്ള വിൽപനയിൽ\nഎന്തെങ്കിലും പേടി വേണോ?', [('A', 'wide', 'രാഹുലേ, ബുട്ടീക്കിന്റെ ഡ്രസ്സുകൾ ഇൻസ്റ്റഗ്രാം വഴി വിൽക്കുമ്പോൾ പേയ്മെന്റ് എങ്ങനെയാണ് എടുക്കുക?'), ('V', 'V', 'നേഹേ, നേരിട്ട് അക്കൗണ്ടിലേക്ക് അയക്കുന്നതിന് പകരം വെബ്സൈറ്റിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വെക്കാം.'), ('A', 'A', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എന്ന് വെച്ചാൽ എന്താണ് ഉദ്ദേശിക്കുന്നത്?'), ('V', 'wide', 'യുപിഐ വഴിയോ കാർഡ് വഴിയോ പണമടയ്ക്കാൻ സഹായിക്കുന്ന ഒരു സംവിധാനമാണിത്.'), ('V', 'V', 'ഇതിന് കെവൈസി രേഖകൾ നൽകണം, ഓരോ കച്ചവടത്തിനും ചെറിയൊരു തുക അവർ എടുക്കും.'), ('A', 'wide', 'എങ്കിൽ കസ്റ്റമർക്ക് വിശ്വസിച്ച് പണമടയ്ക്കാൻ പറ്റുമല്ലോ, ഞാൻ ഇത് നോക്കട്ടെ.')],
 'സുരക്ഷിതമായ പേയ്മെന്റ്\nബിസിനസ് വളർത്തും', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ബുട്ടീക് നടത്തുന്നവർ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ പരീക്ഷിച്ചോ? പണം സുരക്ഷിതമായി ലഭിക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Are you running an Instagram boutique? Using a payment gateway can make your customer transactions safer. Want to know more?',
 cap_mg='Instagram boutique nadathunnavar payment gateway parichicho? Panam safe aayi labhikkan ithu sahayikkum. Kooduthal ariyan agrahamundo?')

duo('spd139', 'spices_export', 'B', 'shop', 'സ്വന്തം വെബ്സൈറ്റോ അതോ\nആമസോൺ പോലുള്ള ഇടങ്ങളോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ സുഗന്ധവ്യഞ്ജനങ്ങൾ വിൽക്കാൻ ആമസോൺ ആണോ അതോ സ്വന്തം സൈറ്റാണോ നല്ലത്?'), ('V', 'V', 'ബിനൂ, ആമസോണിൽ അവർക്ക് വലിയ ട്രാഫിക് ഉണ്ട്, പക്ഷെ അവർക്ക് കമ്മീഷൻ നൽകേണ്ടി വരും.'), ('A', 'A', 'അപ്പോൾ സ്വന്തം വെബ്സൈറ്റ് തുടങ്ങിയാലോ?'), ('V', 'wide', 'അവിടെ നിങ്ങളുടെ ബ്രാൻഡും കസ്റ്റമർ ലിസ്റ്റും സ്വന്തമായിരിക്കും, നിയമങ്ങളും നിങ്ങളുടേതാണ്.'), ('V', 'V', 'ഓർഡറുകൾ നോക്കാനും സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യാനും ആരെങ്കിലും ഉണ്ടെങ്കിൽ സ്വന്തം സൈറ്റാണ് മികച്ചത്.'), ('A', 'wide', 'എന്നാൽ ബ്രാൻഡ് വളർത്താൻ സ്വന്തം വെബ്സൈറ്റ് തന്നെ തുടങ്ങാം.')],
 'ബ്രാൻഡ് വളർത്താൻ\nസ്വന്തം വെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾ വിൽക്കാൻ ഏതാണ് നല്ലത്? ആമസോൺ പോലുള്ള മാർക്കറ്റ് പ്ലേസുകളും സ്വന്തം വെബ്സൈറ്റും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കൂ. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Which is better for selling your products? Understand the difference between marketplaces and your own website. What do you think?',
 cap_mg='Ningalude products vilkkan ethana nallath? Amazon poleulla marketplace-um swantham website-um thammilulla vyathyasam manassilaakkoo. Ningalude abhiprayam enthaanu?')
