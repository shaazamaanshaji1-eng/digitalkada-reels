# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd217', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസിന് ഡൊമെയ്ൻ പ്രധാനമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ വേണോ?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈനിൽ ആളുകൾ കണ്ടെത്താൻ ഡൊമെയ്ൻ വേണം.'), ('A', 'A', 'സോഷ്യൽ മീഡിയ പോരെ?'), ('V', 'wide', 'വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ വിശ്വാസ്യത കൂടും.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ നല്ലൊരു ഡൊമെയ്ൻ വാങ്ങി വെക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ ഉടൻ നോക്കാം.')],
 'ബിസിനസ് വളരാൻ\nഡൊമെയ്ൻ വേണം', topics.CTAS['care'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ പ്രധാനമോ? ഓൺലൈനിൽ ആളുകൾ കണ്ടെത്താൻ ഇത് സഹായിക്കും. ബിസിനസിന് പേര് ഇട്ടോ?',
 cap_en='Is domain important when starting a business back home? It helps people find you online. Named your business yet?',
 cap_mg='Nattil business thudangumbol domain pradhanamo? Online-il alukal kandethan ithu sahayıkkum. Business-nu peru itto?')
