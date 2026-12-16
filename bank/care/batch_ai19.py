# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd087', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസിന് ഓൺലൈൻ കൂട്ട് വേണം', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ബിസിനസിന് ഓൺലൈൻ കൂട്ട് വേണം.'), ('V', 'V', 'ഷഹാനേ, ശരിയാണ്, കൃത്യമായ പ്ലാനിംഗ് വേണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആദ്യം ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഡൊമെയ്ൻ സെറ്റപ്പും സുരക്ഷയും നോക്കണം.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ കാര്യങ്ങൾ കൃത്യമാക്കുക.'), ('A', 'wide', 'ഞാൻ സുഹൃത്തുക്കളോട് സംസാരിക്കാം.')],
 'ബിസിനസ് തുടങ്ങുമ്പോൾ തന്നെ\nസാങ്കേതിക കാര്യങ്ങൾ ശ്രദ്ധിക്കുക', topics.CTAS['care'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് ഓൺലൈനിലേക്ക് മാറ്റുമ്പോൾ അടിസ്ഥാന കാര്യങ്ങൾ കൃത്യമായി ചെയ്യുക. പ്രവാസികൾ നാട്ടിൽ തുടങ്ങുമ്പോൾ ഇത് പ്രധാനമാണ്. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ എന്താണ്?',
 cap_en='Get the technical basics right when starting your business online. This is crucial for new ventures. What is your plan?',
 cap_mg='Puthiya business online aakkumbol basic karyangal sradhikkuka. Ningalude plan enthaanu?')
