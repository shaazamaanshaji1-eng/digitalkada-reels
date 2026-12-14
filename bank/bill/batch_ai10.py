# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('blt047', 'freelancer', 'A', 'office', '3 കാര്യം: ഓൺലൈൻ ബില്ലിംഗ് ശീലങ്ങൾ', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ബില്ലുകൾ അയക്കുമ്പോൾ.'), ('V', 'V', 'നേഹേ, ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെ?'), ('A', 'A', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് ബിൽ നൽകാം.')],
 'ബില്ലുകൾ\nസൂക്ഷിക്കുക.', topics.CTAS['bill'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ബില്ലിംഗ് നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ ബാധിക്കുന്നു?',
 cap_en='3 tips for better online billing habits. Keep your records clear. How do you manage your invoices?',
 cap_mg='3 karyam online billingil sradhikkuka. Kanakkukal ksoothikkan enthu cheyyam? Ningal engane bills anakkunnu?')

duo('bld051', 'shop_owner', 'B', 'canteen', 'ഓട്ടോമാറ്റിക് റസീപ്റ്റ് നൽകാൻ കഴിയുമോ?', [('A', 'wide', 'അമലേ, പണം ലഭിച്ച ഉടനെ.'), ('V', 'V', 'ആതിരേ, റസീപ്റ്റ് അയക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഓട്ടോമാറ്റിക്കായി നൽകാം.'), ('V', 'wide', 'സമയം ലാഭിക്കാം.')],
 'ഓട്ടോമാറ്റിക്\nറസീപ്റ്റ് ബെസ്റ്റ്.', topics.CTAS['bill'][0], theme='crm',
 cap_ml='പണം ലഭിച്ച ഉടനെ ഓട്ടോമാറ്റിക് റസീപ്റ്റ് നൽകാൻ കഴിയുമോ? ഇത് സമയം ലാഭിക്കാൻ സഹായിക്കും. നിങ്ങളുടെ കടയിൽ ഇത് ഉണ്ടോ?',
 cap_en='Can you send automatic receipts instantly? It saves a lot of time. Do you use this feature?',
 cap_mg='Automatic receipt kittiyaal udane anuppamo? Ithu time save cheyyum. Ningalude shop-il ithundo?')
