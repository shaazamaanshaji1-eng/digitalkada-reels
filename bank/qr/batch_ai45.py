# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrt215', 'cafe', 'A', 'cafe', '3 കാര്യം: കഫേയിൽ ക്യൂആർ മെനു', [('A', 'wide', 'റോഷാ, 3 കാര്യം: കഫേയിൽ ക്യൂആർ മെനു'), ('V', 'V', 'ആൽവിനേ, ആദ്യത്തേത്, മേശപ്പുറത്ത് ക്യൂആർ കോഡ് ഒട്ടിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'കസ്റ്റമർ ഫോൺ സ്കാൻ ചെയ്ത് മെനു കാണും.'), ('V', 'V', 'മൂന്നാമതായി, മാറ്റങ്ങൾ എപ്പോഴും അപ്ഡേറ്റ് ചെയ്യാം.'), ('A', 'wide', 'ഇത് വളരെ എളുപ്പമാണല്ലോ.')],
 'സ്മാർട്ടാക്കൂ,\nകഫേ വേഗത്തിലാക്കൂ.', topics.CTAS['qr'][0], theme='tip',
 cap_ml='കഫേയിൽ ക്യൂആർ മെനു വെക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. കസ്റ്റമർക്ക് വളരെ എളുപ്പമായിരിക്കും. നിങ്ങളുടെ കഫേയിൽ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Keep these 3 things in mind when setting up a QR menu in a cafe. Have you tried this yet?',
 cap_mg='Cafe-yil QR menu vekkumbol ee 3 karyangal sradhikkuka. Customer-ku valre eluppamayirikkum.')
