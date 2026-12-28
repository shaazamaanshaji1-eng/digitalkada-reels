# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd210', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേയിൽ ബുക്കിംഗ് മാനേജ്മെന്റ്', [('A', 'wide', 'ജെയ്സൺ, ഹോംസ്റ്റേ ബുക്കിംഗ് എങ്ങനെ എളുപ്പമാക്കാം?'), ('V', 'V', 'നീതൂ, ഒരു ഓൺലൈൻ സിസ്റ്റം വഴി ചെയ്യാം.'), ('A', 'A', 'അഡ്വാൻസ് പേമെന്റ് എടുക്കാമോ?'), ('V', 'wide', 'അത് പ്രൊജക്റ്റ് അനുസരിച്ച് തീരുമാനിക്കാം.'), ('V', 'V', 'എല്ലാ ബുക്കിംഗും ഒരിടത്ത് കാണാം.'), ('A', 'wide', 'ഇത് ഡ്യൂപ്ലിക്കേറ്റ് ബുക്കിംഗ് തടയുമോ?')],
 'ബുക്കിംഗ് എളുപ്പമാക്കാം\nസമയം ലാഭിക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേയിൽ ബുക്കിംഗ് മാനേജ്മെന്റ് എങ്ങനെ സിംപിൾ ആകാം? നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='How to make booking management simple in a homestay? Share your experience.',
 cap_mg='Homestay-il booking management engane simple aakkam? Ningalude anubhavam pankuvekku.')

duo('bkd211', 'consultant', 'B', 'gulfoffice', 'കൺസൾട്ടന്റിന് ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ്', [('A', 'wide', 'ആസിഫേ, കൺസൾട്ടിംഗ് സമയം എങ്ങനെ ബുക്ക് ചെയ്യാം?'), ('V', 'V', 'ഷഹാനേ, ലിങ്ക് വഴി കസ്റ്റമർക്ക് സമയം തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'സമയം മാറിവന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'റീഷെഡ്യൂൾ ചെയ്യാൻ ഓപ്ഷൻ ഉണ്ട്.'), ('V', 'V', 'എല്ലാ അപ്പോയിന്റ്മെന്റും ട്രാക്ക് ചെയ്യാം.'), ('A', 'wide', 'ഇത് കോൾ തിരക്ക് കുറയ്ക്കുമോ?')],
 'സമയം ക്രമീകരിക്കാം\nജോലി എളുപ്പമാക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റ് ആയി ജോലി ചെയ്യുമ്പോൾ അപ്പോയിന്റ്മെന്റുകൾ എങ്ങനെ കൃത്യമായി മാനേജ് ചെയ്യാം? ഈ മാർഗ്ഗം നോക്കൂ.',
 cap_en='How to manage appointments accurately when working as a consultant? Check out this method.',
 cap_mg='Consultant ayi joli cheyyumbol appointment-ukal engane krithyamayi manage cheyyam? Ee margam nokku.')

duo('bkt212', 'clinic', 'B', 'canteen', 'സുഹൃത്തിന് ഈ ബുക്കിംഗ് സിസ്റ്റം അയക്കൂ', [('A', 'wide', 'അമലേ, ക്ലിനിക്കിൽ ബുക്കിംഗ് തെറ്റാറുണ്ടോ?'), ('V', 'V', 'ആതിരേ, അത് ഒഴിവാക്കാൻ സിസ്റ്റം വേണം.'), ('A', 'A', 'എങ്ങനെയാണ് ഇത് സെറ്റ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'സ്റ്റാഫ് കലണ്ടറും സ്ലോട്ടും സെറ്റ് ചെയ്യുക.'), ('V', 'V', 'എല്ലാ ബുക്കിംഗും ഒറ്റ പ്ലാറ്റ്\u200cഫോമിൽ കാണാം.'), ('A', 'wide', 'ഇത് ആർക്കെങ്കിലും അയച്ചു കൊടുക്കണോ?')],
 'പുതിയ ക്ലിനിക്ക് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['book'][0], theme='tip',
 cap_ml='പുതിയ ക്ലിനിക്കും ഷോപ്പും തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to friends starting a new clinic or shop.',
 cap_mg='Puthya clinic-um shop-um thudangunna kootukarkku ee video ayachu kodukku.')

