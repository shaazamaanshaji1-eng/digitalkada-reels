# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd153', 'trader', 'B', 'teashop', 'സ്വന്തമായി ഒരു വെബ് ആപ്പ് വേണമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഞങ്ങളുടെ കടയ്ക്ക് സ്വന്തമായി ഒരു വെബ് ആപ്പ് ആവശ്യമുണ്ടോ?'), ('V', 'V', 'അനൂ, ബിസിനസ് രീതി ആളുകളിൽ നിന്ന് വ്യത്യസ്തമാകുമ്പോൾ സ്വന്തം ആപ്പ് നല്ലതാണ്.'), ('A', 'A', 'സാധാരണ ടൂളുകൾ പോരെ എന്ന് എങ്ങനെ അറിയാം?'), ('V', 'wide', 'നിങ്ങളുടെ ബില്ലിംഗും സ്റ്റോക്കും പ്രത്യേക രീതിയിലാണെങ്കിൽ കസ്റ്റം ആപ്പ് വേണം.'), ('V', 'V', 'ബിസിനസിന്റെ വളർച്ചയ്ക്ക് ഇത് സഹായകരമാകും.'), ('A', 'wide', 'ഞങ്ങളുടെ ആവശ്യങ്ങൾ എന്തൊക്കെയാണെന്ന് ഒന്ന് വിലയിരുത്താം.')],
 'സ്വന്തം ആപ്പ്\nബിസിനസ് വളർത്തും.', topics.CTAS['soft'][0], theme='new',
 cap_ml='നിങ്ങളുടെ സ്ഥാപനത്തിന് സ്വന്തം വെബ് ആപ്പ് ആവശ്യമുണ്ടോ എന്ന് എങ്ങനെ അറിയാം? ബിസിനസ് ആവശ്യങ്ങൾ പരിശോധിച്ചു നോക്കൂ.',
 cap_en='How do you know if your business needs a custom web app? Check your daily operational requirements.',
 cap_mg='Ningalude stapanathinu swantham web app avashyamundo ennu engane ariyam? Business avashyangal parisodhichu nookku.')
