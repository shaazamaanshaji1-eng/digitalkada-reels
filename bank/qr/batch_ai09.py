# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd045', 'bakery', 'B', 'teashop', 'ക്യൂആർ വഴി നേരെ ഓർഡർ വരുമോ?', [('A', 'wide', 'വിഷ്ണൂ, കടയിൽ തിരക്കുള്ളപ്പോൾ ഓർഡർ എടുക്കാൻ ബുദ്ധിമുട്ടാകാറുണ്ട്.'), ('V', 'V', 'അനൂ, ഇതിനുള്ള ചെറിയൊരു വഴി എന്താണെന്ന് അറിയാമോ?'), ('A', 'A', 'ക്യൂആർ കോഡ് വഴി നേരെ വാട്സ്ആപ്പിലേക്ക് മെസ്സേജ് വരും.'), ('V', 'wide', 'വളരെ പെട്ടെന്ന് തന്നെ ഓർഡറുകൾ ശരിയാക്കാം.')],
 'തിരക്ക് കുറയ്ക്കാം\nകൃത്യത നേടാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='ക്യൂആർ കോഡ് സ്കാൻ ചെയ്ത് കസ്റ്റമേഴ്സിന് നേരിട്ട് വാട്സ്ആപ്പിൽ ഓർഡർ നൽകാം. തിരക്കുള്ള സമയത്ത് ഇത് വലിയ സഹായമാണ്. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Customers can send orders directly to WhatsApp by scanning a QR code. Send this to a friend who runs a shop.',
 cap_mg='QR code scan cheythu customers-inu nerittu WhatsApp-il order nalkam. Thirakkulla samayathu ithu valiya sahaayamaanu. Ningalude suhruthukalkku ithu ayachu kodukku.')
