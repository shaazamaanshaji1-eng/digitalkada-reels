# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd070', 'nri_business', 'B', 'gulfoffice', 'ഐഫോൺ ആപ്പിന് എന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ ബിസിനസിന് ഐഫോൺ ആപ്പ്\nചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഷഹാനേ, ഐഫോൺ ആപ്പുകൾ ആപ്പ് സ്റ്റോറിലാണ്\nറിലീസ് ചെയ്യുന്നത്.'), ('A', 'A', 'അതിന്റെ വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ഇതിന് ആപ്പിളിന്റെ വാർഷിക\nമെമ്പർഷിപ്പ് ഫീസ് വരും.'), ('V', 'V', 'ആൻഡ്രോയിഡിനെക്കാൾ ആപ്പിൾ\nറിവ്യൂ പ്രോസസ് കർശനമാണ്.'), ('A', 'wide', 'ഞാൻ ഈ കാര്യം ശ്രദ്ധിക്കാം.')],
 'ഐഫോൺ ആപ്പുകൾക്ക്\nപ്രത്യേക ശ്രദ്ധ വേണം', topics.CTAS['app'][0], theme='new',
 cap_ml='ഐഫോൺ ആപ്പ് നിർമ്മിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഗൾഫിൽ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know when building an iPhone app. Send this to friends doing business in the Gulf.',
 cap_mg='iPhone app nirmikkumbol arinjirikkenda karyangal. Gulf-il business cheyyunna kuttukarkku idhu ayachu kodukku.')
