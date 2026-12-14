# uiux: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd042', 'website_owner', 'A', 'home', 'ഡിസൈൻ മാറ്റാൻ എംപ്ലോയ്മെന്റ് വേണ്ടേ?', [('A', 'wide', 'അരുണേ, ഒരിക്കൽ ഡിസൈൻ കഴിഞ്ഞാൽ മാറ്റം വരുത്താനാകില്ലെന്ന് ചിലർ കരുതുന്നു.'), ('V', 'V', 'സ്നേഹേ, അത് സത്യമാണോ?'), ('A', 'A', 'പ്രോട്ടോടൈപ്പ് ഘട്ടത്തിൽ മാറ്റങ്ങൾ എളുപ്പമാണ്, കോഡിംഗ് ശേഷം മാറ്റം ദുസ്കരം.'), ('V', 'wide', 'പ്ലാൻ ആദ്യം, പിന്നെ പണി.')],
 'പ്ലാൻ ആദ്യം,\nപിന്നെ പണി.', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ഒരിക്കൽ ഡിസൈൻ കഴിഞ്ഞാൽ മാറ്റം വരുത്താനാകില്ലെന്ന് ചിലർ കരുതുന്നു. പ്രോട്ടോടൈപ്പ് ഘട്ടത്തിൽ മാറ്റങ്ങൾ എളുപ്പമാണ്, കോഡിംഗ് ശേഷം മാറ്റം ദുസ്കരം. പ്ലാൻ ആദ്യം, പിന്നെ പണി. നിങ്ങളുടെ പ്രോജക്ടിലും ഇത് ചെയ്തുതീർന്നോ?',
 cap_en="Some think you can't change the design once it's done. Changes are easier in the prototype stage, harder after coding. Plan first, then build. Did you do this in your project?",
 cap_mg='Orikal design kazhinnaal maatham varuthanaakanne ennu chilarar karuthunnu. Prototype ghathatila maathangal elupamaanu, coding shesham maatham duskaram. Plan aadyam, pinne pani. Ningalude projectilum ith cheythiRNAWO?')

duo('uxt043', 'product_team', 'B', 'canteen', '3 കാര്യം: മികച്ച യുഎക്സ് ഡിസൈനിന്', [('A', 'wide', 'അമലേ, മികച്ച യുഎക്സ് ഡിസൈൻ ലഭിക്കാൻ 3 കാര്യം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ആതിരേ, എന്തൊക്കെയാണ് ആവശ്യം?'), ('A', 'A', 'വ്യക്തമായ ബട്ടണുകൾ, കുറച്ച് ഘട്ടങ്ങൾ, എല്ലാ ഫോണിലും വായിക്കാനാകുന്ന ഫോണ്ട്.'), ('V', 'wide', 'ഓരോ ഘട്ടവും പരിശോധിക്കുക, സുഗമമാക്കുക.')],
 'വ്യക്തത,\nകുറച്ച് ഘട്ടം,\nവായിക്കാനാകുന്ന ഫോണ്ട്.', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='മികച്ച യുഎക്സ് ഡിസൈൻ ലഭിക്കാൻ 3 കാര്യം ശ്രദ്ധിക്കണം: വ്യക്തമായ ബട്ടണുകൾ, കുറച്ച് ഘട്ടങ്ങൾ, എല്ലാ ഫോണിലും വായിക്കാനാകുന്ന ഫോണ്ട്. ഓരോ ഘട്ടവും പരിശോധിക്കുക. നിങ്ങളുടെ ആപ്പിലും ഇത് ഉണ്ടോ?',
 cap_en='For good UX design, focus on 3 things: clear buttons, fewer steps, and readable fonts on all phones. Check every step. Do you have this in your app?',
 cap_mg='Mikchha UX design labikkana 3 karyam shraddikkanaam: vyakthamaaya buttons, kurachha ghathan, ella phone-ilum vaikkanaakanum font. Oroot ghathavum parishodhikkuka. Ningalude appilum ith undo?')

