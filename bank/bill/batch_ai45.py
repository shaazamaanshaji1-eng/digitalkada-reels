# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('blt217', 'shop_owner', 'B', 'shop', '3 കാര്യം: ബില്ലിംഗ് സിസ്റ്റം\nതിരഞ്ഞെടുക്കുമ്പോൾ അറിയാൻ', [('A', 'wide', 'സുരേഷേ, നല്ലൊരു ബില്ലിംഗ് സിസ്റ്റം തിരഞ്ഞെടുക്കാൻ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ബിനൂ, ഒന്നാമതായി, ജിഎസ്ഡി ഇൻവോയ്സ് നൽകാൻ കഴിയണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'വാട്സാപ്പിൽ പേയ്മെന്റ് ലിങ്ക് അയക്കാൻ സാധിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, ആര് പണം തന്നു എന്ന് ട്രാക്ക് ചെയ്യാൻ പറ്റണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും വളരെ പ്രധാനമാണ്.')],
 'ശരിയായ സിസ്റ്റം\nതിരഞ്ഞെടുക്കാം', topics.CTAS['bill'][0], theme='tip',
 cap_ml='നല്ലൊരു ബില്ലിംഗ് സിസ്റ്റം തിരഞ്ഞെടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ. ജിഎസ്ഡി ഇൻവോയ്സ്, വാട്സാപ്പ് ലിങ്ക്, പേയ്മെന്റ് ട്രാക്കിംഗ് എന്നിവ പ്രധാനമാണ്. ഇത് സേവ് ചെയ്തു വെക്കൂ.',
 cap_en='3 things to know when choosing a good billing system. GST invoice, WhatsApp link, and payment tracking are important. Save this for later.',
 cap_mg='Nalloru billing system theredukkumbol arinjirikkenda 3 karyangal. GST invoice, WhatsApp link, payment tracking enniva pradhanamanu. Ithu save cheythu vekkoo.')

duo('bld218', 'shop_owner', 'A', 'shop', 'ഓൺലൈൻ ഇൻവോയ്സ് അയക്കുന്നത്\nഎങ്ങനെ എളുപ്പമാക്കാം?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമേഴ്സിന് ഓൺലൈൻ വഴി പെട്ടെന്ന് ഇൻവോയ്സ് അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, ഡിജിറ്റൽ ബില്ലിംഗ് ആപ്പ് വഴി ഇത് സെക്കൻഡുകൾക്കുള്ളിൽ ചെയ്യാം.'), ('A', 'A', 'ഇതിന് പ്രത്യേക പ്രിന്റർ വേണോ?'), ('V', 'wide', 'വേണ്ട, നേരിട്ട് വാട്സാപ്പ് അല്ലെങ്കിൽ ഇമെയിൽ വഴി അയക്കാം.'), ('V', 'V', 'ആര് പണം തന്നു എന്ന സ്റ്റാറ്റസും ഇതിൽ കാണാം.'), ('A', 'wide', 'ഇത് സമയം വളരെ ലാഭിക്കും.')],
 'ഡിജിറ്റൽ ഇൻവോയ്സ്\nസമയം ലാഭിക്കും', topics.CTAS['bill'][0], theme='new',
 cap_ml='കസ്റ്റമേഴ്സിന് ഓൺലൈൻ വഴി പെട്ടെന്ന് ഇൻവോയ്സ് അയക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. ഡിജിറ്റൽ ബില്ലിംഗ് ആപ്പ് വഴി ഇത് എളുപ്പമാക്കാം. ഈ റീൽ പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='See how to send online invoices to customers quickly. Make it easy with a digital billing app. Send this reel to that friend starting a new business.',
 cap_mg='Customers-nu online vazhi pettannu invoice ayakkunnathu engane ennu nokkoo. Digital billing app vazhi ithu eluppamakkam. Ee reel puthiya business thudangunna aa suhruthinu ayachu kodukkoo.')

