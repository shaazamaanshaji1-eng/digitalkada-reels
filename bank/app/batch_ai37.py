# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd175', 'startup_founder', 'B', 'shop', 'ഷോപ്പിന് ആപ്പ് വേണോ വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിലെ സാധനങ്ങൾ വിൽക്കാൻ ആപ്പ് വേണോ വെബ്സൈറ്റ് മതിയോ?'), ('V', 'V', 'ബിനൂ, പുതിയ കസ്റ്റമേഴ്സ് പെട്ടെന്ന് സാധനങ്ങൾ വാങ്ങാൻ വെബ്സൈറ്റ് ആണ് എളുപ്പം.'), ('A', 'A', 'ആപ്പ് ചെയ്യേണ്ട സാഹചര്യം എപ്പോഴാണ് വരുന്നത്?'), ('V', 'wide', 'സ്ഥിരമായി വന്ന് സാധനങ്ങൾ വാങ്ങുന്ന കസ്റ്റമേഴ്സ് ഉണ്ടെങ്കിൽ ആപ്പ് ഉപകാരപ്പെടും.'), ('V', 'V', 'ബിസിനസിന്റെ രീതിക്ക് അനുയോജ്യമായതാണ് തിരഞ്ഞെടുക്കേണ്ടത്.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന അനിയന് ഈ വീഡിയോ അയച്ചുകൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിന് പുതിയ ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ? കസ്റ്റമേഴ്സിന്റെ ആവശ്യങ്ങൾ മനസ്സിലാക്കി ശരിയായ തീരുമാനം എടുക്കൂ. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Does your retail shop need a mobile app or a website? Understand your customer habits before deciding. Send this to a friend starting a new store!',
 cap_mg='Ningalude shoppinu puthiya app veno atho website mathiyo? Customers-inte aavashyangal manassilaakki sariaya theerumanam edukkoo. Puthiya kada thudangunna suhruthinu ee video share cheyyu.')
