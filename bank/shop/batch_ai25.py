# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd114', 'boutique', 'A', 'shop', 'ഇൻസ്റ്റഗ്രാം പേജ് പോരേ,\nവെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'സുരേഷേ, ബൊട്ടീക്കിലെ ഡ്രസുകൾ വിൽക്കാൻ ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം പോരേ?'), ('V', 'V', 'ബിനൂ, ഇൻസ്റ്റഗ്രാമിൽ മെസ്സേജുകൾ നോക്കി പേയ്മെന്റും സ്റ്റോക്കും മാനേജ് ചെയ്യാൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'അപ്പോൾ സ്വന്തം വെബ്സൈറ്റ് വച്ചാൽ എന്താണ് മാറ്റം?'), ('V', 'wide', 'കസ്റ്റമർക്ക് നേരിട്ട് സ്റ്റോക്ക് കണ്ടു വാങ്ങാം, യുപിഐ വഴി പേയ്മെന്റ് ഉടൻ നടക്കും.'), ('V', 'V', 'ഓർഡർ ഡിറ്റെയിൽസ് എല്ലാം ഒറ്റ ഡാഷ്ബോർഡിൽ കിട്ടുകയും ചെയ്യും.'), ('A', 'wide', 'എങ്കിൽ ഇന്നുതന്നെ വെബ്സൈറ്റ് കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'കസ്റ്റമർ ബ്രാൻഡ്\nസ്വന്തം വെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം വഴിയുള്ള ബിസിനസ് കൂടുതൽ എളുപ്പമാക്കാൻ വെബ്സൈറ്റ് സഹായിക്കുമോ? സ്വന്തം ഓൺലൈൻ ഷോപ്പ് വഴി പേയ്മെന്റും സ്റ്റോക്കും കൃത്യമായി കൊണ്ടുപോകാം. നിങ്ങളുടെ ബിസിനസിന് ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='Do you need a website when selling via Instagram? Having your own online store helps manage stock and payments effortlessly. Is your business ready for a website?',
 cap_mg='Instagram vazhiyulla business kooduthal eluppamaakkaan website sahaayikkumo? Swantham online shop vazhi payment-um stock-um krithyamaayi kondupogaam. Ningalude business-nu ithu aavashyamundo?')

duo('spd115', 'nri_seller', 'A', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്\nഗൾഫിലിരുന്ന് നടത്താമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ പ്രോഡക്ട് വിൽക്കാൻ എന്താണ് വഴി?'), ('V', 'V', 'ഷഹാനേ, സ്വന്തമായി ഓൺലൈൻ ഷോപ്പ് ഉണ്ടാക്കിയാൽ എവിടെയിരുന്നും പ്രോഡക്ട് സപ്ലൈ നിയന്ത്രിക്കാം.'), ('A', 'A', 'ഡെലിവറി കാര്യങ്ങൾ എങ്ങനെ കൈകാര്യം ചെയ്യും?'), ('V', 'wide', 'പ്രോഡക്ട് ഡെലിവറി ചെയ്യാനുള്ള ഷിപ്പിങ് പ്ലാനും റിട്ടേൺ പോളിസിയും സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'ദിവസവും സ്റ്റോക്ക് അപ്\u200cഡേറ്റ് ചെയ്യാൻ ഒരാളെ ചുമതലപ്പെടുത്തുകയും വേണം.'), ('A', 'wide', 'എന്നാൽ നാട്ടിലെ ആളെ വച്ച് സ്റ്റോക്ക് നോക്കി ബിസിനസ് തുടങ്ങാം.')],
 'ഗൾഫിലിരുന്നും\nനാട്ടിൽ ബിസിനസ്', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഗൾഫിൽ ഇരുന്നുകൊണ്ട് നാട്ടിൽ ബിസിനസ്സ് നടത്താൻ ഓൺലൈൻ ഷോപ്പ് സഹായിക്കുമോ? കൃത്യമായ ഡെലിവറി പ്ലാനും സ്റ്റോക്ക് മാനേജ്\u200cമെന്റും ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ എളുപ്പമാണ്. ഈ വീഡിയോ പ്രവാസിയായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you run a business in Kerala while being in Gulf? An online shop with a solid shipping plan makes remote management easy. Send this to a friend in Gulf.',
 cap_mg='Gulf-il irunnukondu naattil business nadathaan online shop sahaayikkumo? Krithyamaaya delivery plan-um stock management-um undengil karyangal eluppamaanu. Ee video pravasiyaaya koottukaaranu ayachu kodukkoo.')

duo('spd117', 'spices_export', 'B', 'office', 'ഓൺലൈൻ ഷോപ്പിൽ\nഡെലിവറി എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, സുഗന്ധവ്യഞ്ജനങ്ങൾ ഓൺലൈനായി അയക്കുമ്പോൾ ഡെലിവറി എങ്ങനെ സുരക്ഷിതമാക്കും?'), ('V', 'V', 'നേഹേ, വിശ്വസനീയമായ ഷിപ്പിങ് പാർട്ണറെ കണ്ടെത്തി വെബ്സൈറ്റുമായി ബന്ധിപ്പിക്കണം.'), ('A', 'A', 'ഓർഡർ പോയാൽ കസ്റ്റമർക്ക് നോട്ടിഫിക്കേഷൻ കിട്ടുമോ?'), ('V', 'wide', 'അതെ, ഓർഡർ ലഭിച്ചാലും ഡെലിവറി ആയാലും ഓട്ടോമാറ്റിക് മെസ്സേജുകൾ അയക്കാം.'), ('V', 'V', 'പ്രോഡക്റ്റ് കേടുവന്നാൽ മാറ്റാൻ ഒരു റിട്ടേൺ പോളിസിയും വെബ്സൈറ്റിൽ വേണം.'), ('A', 'wide', 'ഷിപ്പിങ് പ്ലാനും റിട്ടേൺ പോളിസിയും ആദ്യം തന്നെ തയ്യാറാക്കാം.')],
 'കൃത്യമായ ഡെലിവറി\nസംതൃപ്തരായ ഉപഭോക്താക്കൾ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ബിസിനസ്സിൽ ഡെലിവറി മാനേജ്\u200cമെന്റ് എങ്ങനെ ശരിയാക്കാം? ഷിപ്പിങ് പോളിസിയും ഓട്ടോമാറ്റിക് നോട്ടിഫിക്കേഷനും ഉണ്ടെങ്കിൽ കസ്റ്റമർ ഹാപ്പിയാകും. നിങ്ങളുടെ ബിസിനസിൽ ഡെലിവറി സെറ്റാണോ?',
 cap_en='How to effectively manage delivery for an online store? Clear shipping plans and automated order notifications boost buyer confidence. Is your delivery setup ready?',
 cap_mg='Online business-il delivery management engane shariyaakkaam? Shipping policy-vum automatic notification-um undengil customer happy aakum. Ningalude business-il delivery set aano?')
