# bill: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld124', 'service_business', 'A', 'office', 'ആര് പണം തന്നു,\nആര് തന്നില്ല എന്ന് എങ്ങനെ അറിയും?', [('A', 'wide', 'രാഹുലേ, നൂറോളം പേർക്ക് സർവീസ് കൊടുത്തു, പക്ഷെ ആര് പണം തന്നു എന്ന് കൺഫ്യൂഷൻ ആകുന്നു.'), ('V', 'V', 'നേഹേ, ഡിജിറ്റൽ ഇൻവോയ്സിംഗ് സിസ്റ്റം ഉണ്ടെങ്കിൽ ഇത് ഓരോന്നായി ട്രാക്ക് ചെയ്യാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ഹെൽപ്പ് ചെയ്യുന്നത്?'), ('V', 'wide', 'പേയ്മെന്റ് നടക്കുമ്പോൾ തന്നെ സ്റ്റാറ്റസ് ഓട്ടോമാറ്റിക്കായി പെയ്ഡ് എന്ന് മാറും.'), ('V', 'V', 'ബാക്കി തുക തരാനുള്ളവരുടെ ലിസ്റ്റ് മാത്രം ഒരു ഡാഷ്ബോർഡിൽ കാണാൻ പറ്റും.'), ('A', 'wide', 'ഇനി മുതൽ കണക്ക് നോക്കാൻ ബുദ്ധിമുട്ടേണ്ടി വരില്ല.')],
 'പേയ്മെന്റ് ട്രാക്കിംഗ്\nഇനി സിമ്പിൾ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസ്സുകളിൽ പണം തന്നവരെ ട്രാക്ക് ചെയ്യാൻ ഡിജിറ്റൽ വഴി. ബിസിനസ് ആവശ്യങ്ങൾ അനുസരിച്ചാണ് ഇതിന്റെ ഫീച്ചറുകൾ മാറുന്നത്. ഇത് പ്രയോജനപ്പെടുമോ?',
 cap_en='Track payments easily in your service business with digital invoicing. Features vary based on business needs. Is this helpful?',
 cap_mg='Service businessukalil panam thannavare track cheyyan digital vazhi. Business aavashyangal anusarichannu ithinte features marunnath. Ithu prayojanappedumo?')

duo('bld128', 'shop_owner', 'B', 'teashop', 'ഷോപ്പിൽ വരുന്നവർക്ക്\nഡിജിറ്റൽ ബില്ല്', [('A', 'wide', 'വിഷ്ണൂ, കടയിൽ വരുന്നവർക്ക് പേപ്പർ ബില്ലിന് പകരം ഫോണിൽ ബില്ല് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, പറ്റും, ബില്ലിംഗ് സിസ്റ്റം വഴി കസ്റ്റമറുടെ നമ്പറിലേക്ക് ലിങ്ക് അയക്കാം.'), ('V', 'V', 'പുതിയ കട തുടങ്ങുന്നവർക്ക് ഇത് വലിയ ഉപകാരമായിരിക്കും.'), ('A', 'wide', 'അവർക്ക് പിന്നീട് അത് എടുത്തു നോക്കാൻ എളുപ്പമായിരിക്കുമല്ലേ?'), ('V', 'V', 'അതെ, ബില്ലുകൾ നഷ്ടപ്പെടില്ല, നമുക്ക് പേപ്പർ ലാഭിക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'എന്റെ ഈ ഐഡിയ പുതിയ ബിസിനസ് തുടങ്ങുന്ന മകനോട് പറയണം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nമകന് അയച്ചു കൊടുക്കൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='പുതിയതായി ഒരു ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഡിജിറ്റൽ ബില്ലിംഗ് വലിയ സഹായമാണ്. നിങ്ങളുടെ ബിസിനസ് രീതിക്ക് അനുയോജ്യമായത് കണ്ടെത്തൂ. ഈ വിവരം മകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Digital billing is a great help for those starting a new shop. Find what suits your business. Send this to your son.',
 cap_mg='Puthiyathayi oru shop thudangunnavarkku digital billing valiya sahayamanu. Ningalude business reethikku anuyojyamayath kandethu. Ee vivaram makanu ayachu kodukku.')

