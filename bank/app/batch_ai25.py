# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd117', 'startup_founder', 'B', 'teashop', 'ആപ്പ് വേണോ വെബ്സൈറ്റ് മതിയോ?\nതീരുമാനിക്കും മുൻപ്', [('A', 'wide', 'വിഷ്ണൂ, ഞങ്ങളുടെ പുതിയ സംരംഭത്തിന്\nനേരെ ആപ്പ് ഉണ്ടാക്കണോ?'), ('V', 'V', 'അനൂ, ആദ്യം കസ്റ്റമർക്ക് യഥാർത്ഥത്തിൽ ആപ്പ് വേണമോ എന്ന് നോക്കണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് തിരിച്ചറിയുക?'), ('V', 'wide', 'ചിലപ്പോൾ ഒരു വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ കൊണ്ടുതന്നെ കാര്യം നടക്കും.'), ('V', 'V', 'ആപ്പിന്റെയും വെബ്സൈറ്റിന്റെയും ചെലവും സമയവും വ്യത്യസ്തമാണ്.'), ('A', 'wide', 'ഞാൻ ആദ്യം ആവശ്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.')],
 'ആവശ്യത്തിന് അനുസരിച്ച്\nമാത്രം തിരഞ്ഞെടുക്കുക', topics.CTAS['app'][0], theme='crm',
 cap_ml='ആപ്പ് വേണോ വെബ്സൈറ്റ് മതിയോ എന്ന് തീരുമാനിക്കാൻ കസ്റ്റമറുടെ ആവശ്യങ്ങൾ വിലയിരുത്തുക.',
 cap_en='Evaluate customer needs to decide whether you need an app or a website.',
 cap_mg='App venamo website matiyo ennu തീരുമാനikkan customer-ude aavasyangal vilayirutuka.')
