# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd115', 'boutique', 'B', 'shop', 'പുതിയ ഡ്രസ്സുകൾ വരുമ്പോൾ മെനു മാറ്റണോ?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഡ്രസ്സുകൾ വരുമ്പോൾ മെനു മാറ്റണോ?'), ('V', 'V', 'ബിനൂ, ഡിജിറ്റൽ കാറ്റലോഗ് ആണെങ്കിൽ എപ്പോൾ വേണമെങ്കിലും മാറ്റാം.'), ('A', 'A', 'അതിന് പ്രത്യേകം ആപ്പ് വേണോ?'), ('V', 'wide', 'ആപ്പുകൾ ഒന്നും ആവശ്യമില്ല, ക്യൂആർ കോഡ് മാത്രം മതി.'), ('V', 'V', 'ഏത് മാറ്റവും സെക്കൻഡുകൾക്കുള്ളിൽ അപ്ഡേറ്റ് ചെയ്യാം.'), ('A', 'wide', 'ഇത് സമയം ഏറെ ലാഭിക്കും.')],
 'സമയം ലാഭിക്കാൻ\nഡിജിറ്റൽ കാറ്റലോഗ്', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ബോട്ടീക് നടത്തുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to friends who run a boutique.',
 cap_mg='Boutique nadathuna suhruthukalkku ithu ayachu kodukku.')
