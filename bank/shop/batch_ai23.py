# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd107', 'home_baker', 'A', 'cafe', 'സ്വന്തം വെബ്സൈറ്റോ അതോ ആമസോണോ?', [('A', 'wide', 'റോഷാ, സ്വന്തം വെബ്സൈറ്റാണോ ആമസോണാണോ നല്ലത്?'), ('V', 'V', 'ആൽവിനേ, രണ്ടിനും അതിന്റേതായ ഗുണങ്ങളുണ്ട്.'), ('A', 'A', 'സ്വന്തം സൈറ്റിൽ എന്താണ് മെച്ചം?'), ('V', 'wide', 'സ്വന്തം ബ്രാൻഡും കസ്റ്റമേഴ്സിനെ നമുക്ക് കിട്ടും.'), ('V', 'V', 'മാർക്കറ്റ്പ്ലേസിൽ അവരുടെ ട്രാഫിക്കും നിയമങ്ങളുമാണ്.'), ('A', 'wide', 'ഞാൻ സ്വന്തം വെബ്സൈറ്റ് തന്നെ നോക്കാം.')],
 'സ്വന്തം വെബ്സൈറ്റ്\nബ്രാൻഡ് വളർത്താൻ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റോ അതോ മാർക്കറ്റ്പ്ലേസോ ഏതാണ് നല്ലത്? വ്യത്യാസങ്ങൾ മനസ്സിലാക്കി തീരുമാനം എടുക്കുക. ഇത് കാണുക.',
 cap_en='Own website or marketplace, which is better? Understand the differences to decide. Watch this.',
 cap_mg='Own website aano marketplace aano nallathu? Vythyasangal manassilakki theerumanam edukkan ee video kanuka.')

duo('spd108', 'boutique', 'B', 'shop', 'ഡെലിവറി എങ്ങനെയാണ് ഓൺലൈൻ ഷോപ്പിൽ?', [('A', 'wide', 'സുരേഷേ, ഡെലിവറി എങ്ങനെയാണ് ഓൺലൈൻ ഷോപ്പിൽ നടക്കുന്നത്?'), ('V', 'V', 'ബിനൂ, കൊറിയർ സർവീസ് വഴി സാധനങ്ങൾ അയക്കാം.'), ('A', 'A', 'അതിന്റെ പ്ലാൻ എങ്ങനെ തയ്യാറാക്കും?'), ('V', 'wide', 'ആളുകൾ ഓർഡർ ചെയ്യുമ്പോൾ പാക്ക് ചെയ്ത് നൽകണം.'), ('V', 'V', 'ഷിപ്പിംഗ് ചാർജും സ്ഥലവും മുൻകൂട്ടി നിശ്ചയിക്കണം.'), ('A', 'wide', 'ഞാൻ ഒരു നല്ല ഡെലിവറി പ്ലാൻ ഉണ്ടാക്കാം.')],
 'ഡെലിവറി പ്ലാൻ\nകൃത്യമായി ചെയ്യുക', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പിൽ ഡെലിവറി എങ്ങനെ മാനേജ് ചെയ്യാം എന്ന് നോക്കാം. കൊറിയർ സർവീസുകളും ഷിപ്പിംഗും പ്ലാൻ ചെയ്യുക. ഇത് അറിയാൻ കാണുക.',
 cap_en='How to manage delivery in an online shop. Plan your courier services and shipping. Watch to learn.',
 cap_mg='Delivery engane online shop-il manage cheyyam? Courier services and shipping plan cheyyunathu engane ennu nokku.')
