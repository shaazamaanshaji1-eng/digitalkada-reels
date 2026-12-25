# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd160', 'supermarket', 'A', 'hotellobby', 'കടയിലെ തിരക്ക് ക്യൂആർ മാറ്റി തരുമോ?', [('A', 'wide', 'ജെയ്സൺ, സൂപ്പർമാർക്കറ്റിൽ തിരക്കുള്ളപ്പോൾ ഉൽപ്പന്ന വിവരങ്ങൾ കൊടുക്കാൻ വയ്യ.'), ('V', 'V', 'നീതൂ, ക്യൂആർ ഡിസ്പ്ലേ വെച്ചാൽ ഫോണിൽ ഓഫറുകൾ കാണാം.'), ('A', 'A', 'ഇതിന് വലിയ രീതിയിലുള്ള കോഡിംഗ് വേണോ?'), ('V', 'wide', 'ലളിതമായ കാറ്റലോഗ് വെബ്സൈറ്റ് വഴി ഇത് ചെയ്യാം.'), ('V', 'V', 'ഏതൊക്കെ വിവരങ്ങൾ കാണിക്കണം എന്നത് അനുസരിച്ച് പ്ലാൻ ചെയ്യാം.'), ('A', 'wide', 'ഇത് എങ്ങനെ ഡിസൈൻ ചെയ്യണം എന്ന് ആലോചിക്കാം.')],
 'കടയിലെ തിരക്കുകൾ കുറയ്ക്കാം\nഡിജിറ്റൽ സിസ്റ്റം നൽകാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='സൂപ്പർമാർക്കറ്റിലെ തിരക്ക് കുറയ്ക്കാനും വിവരങ്ങൾ കസ്റ്റമർക്ക് നൽകാനും ക്യൂആർ കോഡ് സഹായിക്കും. ലളിതമായ ഓൺലൈൻ കാറ്റലോഗ് വഴി ഉൽപ്പന്നങ്ങൾ കാണിക്കാം. കൂടുതൽ കാര്യങ്ങൾ അറിയണോ?',
 cap_en='Can QR codes help manage crowd in a supermarket. Show products and details via a simple digital catalogue. Want to check this out?',
 cap_mg='Supermarket-ile thirakku kurakkan QR code sahikkumo. Simple online catalogue vazhi products kanikkam. Kooduthal ariyano?')
