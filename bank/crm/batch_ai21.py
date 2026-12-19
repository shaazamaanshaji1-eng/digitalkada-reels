# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crt098', 'trader', 'B', 'canteen', '3 കാര്യം: സിആർഎം തുടങ്ങുമ്പോൾ', [('A', 'wide', 'അമലേ, ബിസിനസിൽ സിആർഎം തുടങ്ങുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ആതിരേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമാണ്.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്, സെയിൽസ് പ്രോസസ്സ് ലളിതമായി ഡിഫൈൻ ചെയ്യുക.'), ('V', 'V', 'രണ്ട്, ഫോളോ അപ്പ് തിയതികൾ ട്രാക്ക് ചെയ്യുക. മൂന്ന്, റെഡിമേഡ് വേണോ കസ്റ്റം വേണോ എന്ന് പരിശോധിക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെക്കാം.')],
 'ശരിയായ സിആർഎം\nമികച്ച വളർച്ച.', topics.CTAS['crm'][0], theme='tip',
 cap_ml='സിആർഎം നടപ്പിലാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='3 essential things to evaluate before choosing a CRM system for your business.',
 cap_mg='3 karyam: CRM thudangumbol shradhikkan. Ee tips nokku.')

