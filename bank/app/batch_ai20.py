# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd094', 'nri_business', 'A', 'gulfoffice', 'വെബ്സൈറ്റ് വേണോ അതോ ആപ്പ് മതിയോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ പുതിയ ബിസിനസിന് ആദ്യം വെബ്സൈറ്റ് ആണോ അതോ ആപ്പ് ആണോ വേണ്ടത്?'), ('V', 'V', 'ഷഹാനേ, കസ്റ്റമേഴ്സ് ഫോണിൽ എപ്പോഴും ഉപയോഗിക്കാൻ എന്തെങ്കിലും വേണോ എന്ന് നോക്കണം.'), ('A', 'A', 'വെബ്സൈറ്റ് കൊണ്ട് ആ കാര്യം നടക്കില്ലേ?'), ('V', 'wide', 'ചിലപ്പോൾ വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ കൊണ്ടുതന്നെ ആ കാര്യം എളുപ്പത്തിൽ നടക്കും.'), ('V', 'V', 'ആപ്പിന്റെ ചെലവും സമയവും ഓരോ പ്രൊജക്റ്റിനും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'ഞാൻ ആപ്പ് ചെയ്യുന്നതിന് മുൻപ് ഈ കാര്യങ്ങൾ ആലോചിക്കാം.')],
 'ആപ്പ് വേണോ വെബ്സൈറ്റ്\nമതിയോ എന്ന് നോക്കൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='ബിസിനസിനായി ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ എന്ന് എങ്ങനെ തീരുമാനിക്കാം? ചെലവും സമയവും പ്രൊജക്റ്റിന് അനുസരിച്ച് മാറും. സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to decide whether your business needs an app or just a website? Cost and timeline vary by project. Send this to your friends.',
 cap_mg='Business-inu app venamo atho website mathiyo ennu engane theerumanikkam? Send this to a friend in the Gulf.')
