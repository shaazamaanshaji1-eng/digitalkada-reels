# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrt048', 'boutique', 'B', 'shop', '3 കാര്യം: ഷോപ്പിൽ ക്യൂആർ കാറ്റലോഗ്', [('A', 'wide', 'സുരേഷേ, കടയിൽ വരുന്നവർക്ക് എല്ലാ സാധനങ്ങളും കാണാൻ പറ്റുന്നില്ലേ?'), ('V', 'V', 'ബിനൂ, ഇതിന് എന്ത് പരിഹാരമുണ്ട്?'), ('A', 'A', 'ഒരു ക്യൂആർ കോഡ് വെച്ചാൽ ഉൽപ്പന്നങ്ങളുടെ ലിസ്റ്റ് കാണാം.'), ('V', 'wide', 'ഫീച്ചറുകളും ചിലവും ഓരോ പ്രൊജക്റ്റിനും മാറും.')],
 'ഉൽപ്പന്നങ്ങൾ കാണിക്കാൻ\nഡിജിറ്റൽ കാറ്റലോഗ്', topics.CTAS['qr'][0], theme='tip',
 cap_ml='ഷോപ്പുകളിൽ ക്യൂആർ കാറ്റലോഗ് ഉപയോഗിക്കുന്നത് വഴി ഉപഭോക്താക്കൾക്ക് കൂടുതൽ ഉൽപ്പന്നങ്ങൾ കാണാൻ സാധിക്കും. പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ അറിയൂ.',
 cap_en='Three things to know about setting up a QR catalogue in your boutique. Make it easy for customers to browse.',
 cap_mg='3 karyam: Shop-il QR catalogue vekkum munpu ariyanam. Ithengane cheyyam?')

duo('qrd049', 'supermarket', 'A', 'shop', 'കടയിലെ തിരക്ക് കുറയ്ക്കാൻ ക്യൂആർ കോഡ്', [('A', 'wide', 'സുരേഷേ, ബില്ലിംഗ് കൗണ്ടറിൽ വലിയ തിരക്കാണോ?'), ('V', 'V', 'ബിനൂ, ആളുകൾ ക്യൂ നിൽക്കുന്നത് ബുദ്ധിമുട്ടാകുന്നുണ്ടോ?'), ('A', 'A', 'ഉൽപ്പന്നങ്ങളുടെ വിവരങ്ങൾ ക്യൂആർ വഴി കാണിച്ചു കൊടുക്കാം.'), ('V', 'wide', 'ആവശ്യമായ ഫീച്ചറുകൾ ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'തിരക്കേറിയ സമയത്ത്\nസൗകര്യങ്ങൾ മെച്ചപ്പെടുത്താം', topics.CTAS['qr'][0], theme='crm',
 cap_ml='സൂപ്പർമാർക്കറ്റുകളിൽ തിരക്ക് ഒഴിവാക്കാൻ ഡിജിറ്റൽ സംവിധാനങ്ങൾ സഹായിക്കും. ക്യൂആർ കോഡ് ഉപയോഗിച്ച് ഉപഭോക്താക്കൾക്ക് സമയം ലാഭിക്കാം.',
 cap_en='Manage rush hours better with smart digital tools in your store. How do you handle customer queues?',
 cap_mg='Supermarket-il thirakku kkurakkan ithu sahayam aakum. Ippol thanne ithu kurichu chinthikkuka.')

duo('qrt052', 'cafe', 'A', 'teashop', '3 കാര്യം: ക്യൂആർ മെനു തുടങ്ങുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ഡിജിറ്റൽ മെനു വെക്കാൻ ഉദ്ദേശിക്കുന്നുണ്ടോ?'), ('V', 'V', 'അനൂ, തുടക്കത്തിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'ആവശ്യമായ പേജുകളും ഫീച്ചറുകളും കൃത്യമായി തീരുമാനിക്കുക.'), ('V', 'wide', 'ചിലവും സമയവും ഓരോ പ്രൊജക്റ്റിനും വ്യത്യാസപ്പെട്ടിരിക്കും.')],
 'കൃത്യമായ പ്ലാനിങ് ഉണ്ടെങ്കിൽ\nതുടക്കം എളുപ്പമാക്കാം', topics.CTAS['qr'][0], theme='tip',
 cap_ml='ക്യൂആർ മെനു തുടങ്ങുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ. ബിസിനസ് ഉടമകൾ ഇത് അറിഞ്ഞിരിക്കണം.',
 cap_en='Three key things to plan before setting up a QR menu for your business. Share this with a friend.',
 cap_mg='3 karyam: QR menu thudangum munpu ariyendathu. Puthiya oru shop thudangunna swantham kootukaranu ithu ayachukodukku.')

