# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act178', 'busy_owner', 'A', 'office', '3 കാര്യം: എഐ കണ്ടന്റ് ഉപയോഗിക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, എഐ ഉപയോഗിച്ച് സോഷ്യൽ മീഡിയ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഏതാണ്?'), ('V', 'V', 'നേഹേ, ഒന്ന്, ബിസിനസിന്റെ റൂൾസ് കൃത്യമായി എഐക്ക് നൽകുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, പോസ്റ്റുകൾ പബ്ലിഷ് ചെയ്യും മുൻപ് വായിച്ചു നോക്കുക.'), ('V', 'V', 'മൂന്ന്, വിവരങ്ങളിൽ തെറ്റുകൾ ഇല്ലെന്ന് ഉറപ്പ് വരുത്തുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ എഐ കൊണ്ട് സമയം ലാഭിക്കാം.')],
 'എഐ കണ്ടന്റിൽ വ്യക്തമായ\nറൂളുകൾ എപ്പോഴും നൽകൂ', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ കണ്ടന്റ് ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ കണ്ടന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to keep in mind while using AI for business content. Comment CONTENT for more details.',
 cap_mg='AI content upayogikkumbol sradhikkaendathumaya 3 karyangal. Kooduthal ariyaan CONTENT ennu comment cheyyoo.')

