# bill: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld054', 'shop_owner', 'A', 'shop', 'ആര് പേ ചെയ്തു,\nആര് ചെയ്തില്ല എന്ന് എങ്ങനെ അറിയും?', [('A', 'wide', 'സുരേഷേ, കടയിലെ നൂറുകണക്കിന് ഓർഡറുകളിൽ ആര് പണം തന്നു എന്ന് നോക്കാൻ വലിയ പാടാണല്ലോ.'), ('V', 'V', 'ബിനൂ, ഒരു ഡിജിറ്റൽ ബില്ലിംഗ് സിസ്റ്റം ഉണ്ടെങ്കിൽ ഇത് ട്രാക്ക് ചെയ്യുന്നത് എളുപ്പമാണ്.'), ('A', 'A', 'അതിൽ ഓരോ പേയ്മെന്റും പ്രത്യേകം കാണിക്കുമോ?'), ('V', 'wide', 'ഓരോ ഇൻവോയ്സിന് നേരെയും പെയ്ഡ് അല്ലെങ്കിൽ പെൻഡിംഗ് എന്ന് ഓട്ടോമാറ്റിക്കായി വരും.'), ('V', 'V', 'ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് നോക്കി സമയം കളയേണ്ടി വരില്ല എന്നതാണ് ഇതിന്റെ ഗുണം.'), ('A', 'wide', 'ഇത് ബിസിനസ്സ് കണക്കുകൾ കൃത്യമാക്കാൻ സഹായിക്കും, ഞാൻ ഇത് ഉടനെ തുടങ്ങാം.')],
 'പേയ്മെന്റ് ട്രാക്കിംഗ്\nബിസിനസ്സിന് കൃത്യത നൽകുന്നു', topics.CTAS['bill'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിലെ ഓരോ ഓർഡറിന്റെയും പേയ്മെന്റ് സ്റ്റാറ്റസ് കൃത്യമായി ട്രാക്ക് ചെയ്യാം. ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് നോക്കി സമയം കളയേണ്ടതില്ല. ഈ വീഡിയോ ഒന്ന് കണ്ടു നോക്കൂ.',
 cap_en='Track every payment status in your shop accurately. No more wasting time checking bank statements manually. Check out this video.',
 cap_mg='Ningalude shoppile oro order-inteyum payment status krithyamayi track cheyyam. Bank statement nokki samayam kalayendathilla. Ee video onnu kandu nokkoo.')

duo('bld055', 'wholesale', 'A', 'canteen', 'ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈൻ\nആയി നൽകുന്നത് എങ്ങനെ?', [('A', 'wide', 'അമലേ, ഹോൾസെയിൽ ബിസിനസ്സിൽ ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈനായി നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'ആതിരേ, പറ്റും, ഇൻവോയ്സിങ് സോഫ്റ്റ്\u200cവെയറുകൾ വഴി ജിഎസ്ടി വിവരങ്ങൾ ചേർത്ത് ബില്ലുകൾ ഉണ്ടാക്കാം.'), ('A', 'A', 'അതിൽ ടാക്സ് കണക്കുകൾ ഒക്കെ തനിയെ വരുമോ?'), ('V', 'wide', 'അതെ, ഐറ്റം സെലക്ട് ചെയ്യുമ്പോൾ തന്നെ ടാക്സ് സ്ലാബ് അനുസരിച്ച് തുക കണക്കാക്കും.'), ('V', 'V', 'ഇത് കസ്റ്റമർക്ക് ഇമെയിൽ വഴിയോ വാട്സാപ്പ് വഴിയോ ഉടനെ തന്നെ അയച്ചു കൊടുക്കാം.'), ('A', 'wide', 'എങ്കിൽ പേപ്പർ ബില്ലിന്റെ ആവശ്യം കുറയുമല്ലോ, ഇത് നല്ലതാണ്.')],
 'ഡിജിറ്റൽ ഇൻവോയ്സിങ്\nസമയവും പേപ്പറും ലാഭിക്കുന്നു', topics.CTAS['bill'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിൽ ജിഎസ്ടി ഇൻവോയ്സുകൾ ഓൺലൈനായി നിർമ്മിക്കുന്നത് എങ്ങനെയെന്ന് മനസ്സിലാക്കൂ. ഇത് ടാക്സ് കണക്കുകൾ എളുപ്പമാക്കും. കൂടുതൽ വിവരങ്ങൾക്കായി വീഡിയോ കാണുക.',
 cap_en='Understand how to generate GST invoices online for your business. It simplifies tax calculations and billing. Watch for more details.',
 cap_mg='Ningalude business-il GST invoice-ukal online-ayi nirmikkunnathu enganeyennu manassilakkoo. Ithu tax kanakku-kal eluppamakku. Kooduthal vivarangalkkayi video kaanuka.')

duo('bld057', 'nri_business', 'A', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്സിൽ\nഓട്ടോമാറ്റിക് റസീപ്റ്റ് നൽകണോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ എന്റെ ഷോപ്പിൽ കസ്റ്റമർ പണം അടച്ചാൽ ഉടൻ റസീപ്റ്റ് അയക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ പേയ്മെന്റ് സിസ്റ്റം ഉണ്ടെങ്കിൽ അവർക്ക് ഓട്ടോമാറ്റിക് ആയി റസീപ്റ്റ് ലഭിക്കും.'), ('A', 'A', 'ഞാൻ അവിടെ ഇല്ലാത്തപ്പോൾ ഇത് നടക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും, സിസ്റ്റം സെറ്റ് ചെയ്താൽ നിങ്ങളുടെ സാന്നിധ്യം ഇല്ലാതെ തന്നെ ഇത് നടക്കും.'), ('V', 'V', 'ഇത് കസ്റ്റമേഴ്സിന് ബിസിനസ്സിലുള്ള വിശ്വാസം വർദ്ധിപ്പിക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'സൂപ്പർ, പ്രവാസികൾക്ക് ബിസിനസ് നിയന്ത്രിക്കാൻ ഇത് വലിയ സഹായമാകും.')],
 'ഓട്ടോമാറ്റിക് റസീപ്റ്റുകൾ\nവിശ്വാസ്യത വർദ്ധിപ്പിക്കുന്നു', topics.CTAS['bill'][0], theme='new',
 cap_ml='പ്രവാസികൾക്ക് അവരുടെ നാട്ടിലെ ബിസിനസ്സ് കൂടുതൽ കാര്യക്ഷമമായി നിയന്ത്രിക്കാം. ഓട്ടോമാറ്റിക് റസീപ്റ്റുകൾ നൽകുന്ന രീതിയെക്കുറിച്ച് അറിയൂ. നിങ്ങളുടെ പ്രവാസി സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='NRIs can manage their local businesses more efficiently. Learn about automated receipt systems. Send this to your NRI friends.',
 cap_mg='Pravasikalkku avarude nattile business kooduthal karyakshamamayi niyandrikkam. Automatic receipt-ukal nalkunna reethiye kurichu ariyu. Ningalude pravasi suhruthukkalkku ithu ayachu kodukku.')

duo('bld058', 'shop_owner', 'A', 'teashop', 'കസ്റ്റമർ ബില്ല് ചോദിച്ചാൽ\nഎങ്ങനെ ഓൺലൈനായി നൽകാം?', [('A', 'wide', 'വിഷ്ണൂ, കടയിൽ വരുന്നവർ ബില്ല് ചോദിക്കുമ്പോൾ എളുപ്പത്തിൽ അത് ഫോണിൽ അയക്കാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'അനൂ, ഒരു ക്യുആർ കോഡ് സ്കാൻ ചെയ്താൽ അവർക്ക് തന്നെ ബില്ല് ഡൗൺലോഡ് ചെയ്യാം.'), ('A', 'A', 'അതല്ലാതെ വാട്സാപ്പിൽ നേരിട്ട് അയക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിൽ കസ്റ്റമർ നമ്പർ കൊടുത്താൽ ലിങ്ക് ആയി അയക്കാം.'), ('V', 'V', 'ഇത് പേപ്പർ ലാഭിക്കാനും കസ്റ്റമർക്ക് ബില്ല് സൂക്ഷിക്കാനും എളുപ്പമാണ്.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന എന്റെ അനിയന് ഇത് ഉപകാരപ്പെടും, അവന് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nഅനിയന് ഇത് അയക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='കടയിൽ വരുന്നവർക്ക് ഡിജിറ്റൽ ബില്ലുകൾ നൽകുന്നത് ബിസിനസ്സ് മെച്ചപ്പെടുത്താൻ സഹായിക്കും. പുതിയതായി ബിസിനസ്സ് തുടങ്ങുന്നവർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Providing digital bills to customers helps improve business efficiency. Send this video to someone starting a new business.',
 cap_mg='Kadayil varunnavarkku digital bill-ukal nalkunnathu business mechappeduthan sahayikkum. Puthiyathayi business thudangunnavarkku ee video ayachu kodukku.')

