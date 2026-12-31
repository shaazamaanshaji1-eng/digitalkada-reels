# bill: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld180', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്സ് പേയ്മെന്റ്\nഎങ്ങനെ കാണാം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ ഇരുന്ന് നാട്ടിലെ ബിസിനസ്സ് പേയ്മെന്റുകൾ എങ്ങനെ നിരീക്ഷിക്കും?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ ഇൻവോയ്സിങ് വഴി എല്ലാ ബില്ലുകളും തത്സമയം കാണാൻ സാധിക്കും.'), ('A', 'A', 'കസ്റ്റമർ പണം അടച്ചാൽ എനിക്ക് അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'അതെ, പേയ്മെന്റ് ലിങ്ക് വഴി പണം വന്നാൽ ഡാഷ്\u200cബോർഡിൽ അപ്\u200cഡേറ്റ് വരും.'), ('V', 'V', 'നാട്ടിലെ സ്ഥാപനത്തിന്റെ സാമ്പത്തിക കാര്യങ്ങൾ സുതാര്യമായി സൂക്ഷിക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ സിസ്റ്റം വഴി നോക്കാം.')],
 'ബിസിനസ് ട്രാക്കിംഗ്\nഎവിടെ നിന്നും', topics.CTAS['bill'][0], theme='crm',
 cap_ml='പ്രവാസികൾക്ക് നാട്ടിലെ ബിസിനസ്സ് കണക്കുകൾ ഓൺലൈൻ ഇൻവോയ്സിങ് വഴി എവിടെയിരുന്നും പരിശോധിക്കാം. പണം ലഭിച്ച വിവരങ്ങൾ അപ്പപ്പോൾ അറിയാം. നാട്ടിൽ ബിസിനസ്സ് ചെയ്യുന്ന പ്രവാസികൾ ഇത് ശ്രദ്ധിക്കുമല്ലോ?',
 cap_en='NRIs can track their business invoices and payments in Kerala from anywhere using online billing systems. Get instant updates on customer payments. Are you managing your payments online?',
 cap_mg='Pravasikalkku naattile business kanakkukal online invoicing vazhi evideyirunnum parisodhikkaam. Panam labhicha vivarangal appappol ariyam. Naattil business cheyyunna pravasikal ithu sradhikkumallo?')

duo('bld181', 'service_business', 'A', 'office', 'കസ്റ്റമർ ആട്ടോമാറ്റിക് റസീപ്റ്റ്\nഎങ്ങനെ ചോദിക്കും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർമാർക്ക് പണം അടച്ച ഉടൻ റസീപ്റ്റ് നൽകാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, ഡിജിറ്റൽ പേയ്മെന്റ് സിസ്റ്റം വഴി ഓട്ടോമാറ്റിക് റസീപ്റ്റ് സെറ്റ് ചെയ്യാം.'), ('A', 'A', 'ഇതിന് പ്രത്യേക ഫോർമാറ്റ് ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'നിങ്ങളുടെ സ്ഥാപന വിവരങ്ങളും ടാക്സ് ഡീറ്റെയിൽസും ചേർത്ത ഫോർമാറ്റ് ഉണ്ടാക്കാം.'), ('V', 'V', 'കസ്റ്റമർ പേയ്മെന്റ് പൂർത്തിയാക്കിയാൽ സിസ്റ്റം വഴി ഇത് ലഭിക്കും.'), ('A', 'wide', 'ഇത് സർവീസ് കൂടുതൽ നല്ലതാക്കും.')],
 'കൃത്യമായ ബില്ലിംഗ്\nനല്ല വിശ്വാസം', topics.CTAS['bill'][0], theme='new',
 cap_ml='കസ്റ്റമർമാർക്ക് ഡിജിറ്റൽ റസീപ്റ്റുകൾ ഓട്ടോമാറ്റിക്കായി നൽകുന്നത് ബിസിനസ്സിലുള്ള വിശ്വാസ്യത കൂട്ടും. മാനുവൽ ജോലികൾ കുറയ്ക്കാനും ഇത് സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് ഉണ്ടോ?',
 cap_en='Providing automatic digital receipts builds trust with customers and reduces manual work. Have you implemented automated receipts in your business?',
 cap_mg='Customer-maarkku digital receipt-ukal automatically nalkunnathu business-ilulla viswasayatha kootum. Manual jolykal kurakkaanum ithu sahaayikkum. Ningalude business-il ithu undo?')
