# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd232', 'bakery', 'B', 'shop', 'ക്യൂആർ കാറ്റലോഗിന് ആപ്പ് വേണോ?', [('A', 'wide', 'സുരേഷേ, ബേക്കറിയിലെ പലഹാരങ്ങൾ കാണിക്കാൻ ക്യൂആർ വച്ചാൽ ആപ്പ് ഡൗൺലോഡ് ചെയ്യണമോ?'), ('V', 'V', 'ബിനൂ, ഒരിക്കലുമില്ല! ക്യാമറ തുറന്ന് സ്കാൻ ചെയ്താൽ ബ്രൗസറിൽ പേജ് തുറക്കും.'), ('A', 'A', 'കസ്റ്റമർ ഫോൺ സ്പേസ് പോകും എന്ന് പേടിക്കേണ്ടല്ലോ?'), ('V', 'wide', 'ഇല്ല! ഒരു വെബ്സൈറ്റ് പോലെ ഏത് ഫോണിലും പെട്ടെന്ന് ലോഡ് ആകും.'), ('V', 'V', 'വിലയും മറ്റ് വിവരങ്ങളും ലളിതമായി നോക്കി മനസ്സിലാക്കാൻ സാധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് പെട്ടെന്ന് കസ്റ്റമർക്ക് ഉപയോഗിക്കാം!')],
 'സ്കാൻ ചെയ്താൽ ഉടനടി\nമെനു ഫോണിൽ കാണാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ഒരു ആപ്പും ഡൗൺലോഡ് ചെയ്യാതെ തന്നെ ബേക്കറിയിലെ ഐറ്റങ്ങൾ ഫോണിൽ കാണിക്കാം. ക്യൂആർ വെബ് സൊല്യൂഷനുകളെക്കുറിച്ച് അറിയാൻ താത്പര്യമുണ്ടോ?',
 cap_en='Display your bakery products on mobile screens instantly without downloading any app. Want to learn more about QR web solutions?',
 cap_mg='Oru app-um download cheyyaathe thanne bakery-ile items phone-il kaanikkaam. QR web solutions-ne kurichu ariyaan thaalparyamundo?')

