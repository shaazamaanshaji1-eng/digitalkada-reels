# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd278', 'startup', 'B', 'office', 'പിഡബ്ല്യുഎ എന്നാൽ എന്താണ്?\nആപ്പും വെബ്സൈറ്റും തമ്മിലുള്ള മാറ്റം', [('A', 'wide', 'രാഹുലേ, എല്ലാവരും ഈ പിഡബ്ല്യുഎ എന്ന് പറയുന്നുണ്ടല്ലോ, ഇത് വെബ്സൈറ്റിൽ നിന്ന് എങ്ങനെ വ്യത്യാസപ്പെട്ടിരിക്കുന്നു?'), ('V', 'V', 'നേഹേ, ലളിതമായി പറഞ്ഞാൽ, ഒരു ആപ്പിന്റെ ഗുണങ്ങളുള്ള വെബ്സൈറ്റാണിത്.'), ('A', 'A', 'പ്രത്യേകിച്ച് എന്തൊക്കെ ഗുണങ്ങളാണ് ഇതിൽ കിട്ടുക?'), ('V', 'wide', 'ഇന്റർനെറ്റ് കുറവാണെങ്കിലും പ്രവർത്തിക്കും, കൂടാതെ നോട്ടിഫിക്കേഷനുകൾ അയക്കാനും സാധിക്കും.'), ('V', 'V', 'സാധാരണ വെബ്സൈറ്റിനേക്കാൾ വേഗത്തിൽ ഫോണിൽ ഇത് ലോഡ് ആകും.'), ('A', 'wide', 'അപ്പോൾ വെബ്സൈറ്റും ആപ്പും കൂടി ചേർന്ന ഒരു ഹൈബ്രിഡ് സിസ്റ്റം പോലെയാണല്ലേ.')],
 'ആപ്പും വെബ്സൈറ്റും\nചേർന്ന പുത്തൻ വഴി', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റിന്റെ ലളിതവും ആപ്പിന്റെ വേഗതയും ചേർന്നതാണ് പിഡബ്ല്യുഎ. സ്റ്റാർട്ടപ്പുകൾക്ക് ഇത് വളരെ ഗുണകരമാണ്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="PWA combines the best of websites and mobile apps. It's fast, works offline, and sends notifications. Is it right for your startup?",
 cap_mg='PWA ennal enthanu? App-um website-um thammilulla vyathyasam enthanu? Startup thudangunnavar ithu nannayi manassilakkuka.')
