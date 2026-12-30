# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd224', 'homestay', 'A', 'hotellobby', 'ഹോംസ്റ്റേയിൽ അഡ്വാൻസ്\nവാങ്ങാൻ സിസ്റ്റം വേണോ?', [('A', 'wide', 'ജെയ്സൺ, ഹോംസ്റ്റേയിൽ ബുക്കിംഗ് ഉറപ്പിക്കാൻ അഡ്വാൻസ് പേമെന്റ് എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നീതൂ, പറ്റും, ബുക്കിംഗ് സമയത്ത് തന്നെ ഒരു നിശ്ചിത തുക ഓൺലൈനായി വാങ്ങാവുന്നതാണ്.'), ('A', 'A', 'അത് ഓരോ സീസണിലും മാറ്റാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, സീസൺ അനുസരിച്ചുള്ള മാറ്റങ്ങൾ നിങ്ങൾക്ക് സ്വയം തീരുമാനിക്കാം.'), ('V', 'V', 'പേമെന്റ് കഴിഞ്ഞാൽ ഉടൻ റൂം ഇൻവെന്ററിയിൽ നിന്ന് കുറയുകയും ചെയ്യും.'), ('A', 'wide', 'അപ്പോൾ ഡബിൾ ബുക്കിംഗ് പേടി വേണ്ടല്ലോ.')],
 'അഡ്വാൻസ് പേമെന്റ്\nസുരക്ഷിതമായ ബുക്കിംഗ്', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേ ബിസിനസ് ചെയ്യുന്നവർക്ക് അഡ്വാൻസ് പേമെന്റ് സിസ്റ്റം എങ്ങനെ ഗുണകരമാകും എന്ന് നോക്കാം. ഡബിൾ ബുക്കിംഗ് ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Secure your homestay bookings with advance payments. Avoid double booking issues with a simple system. Share this information with others.',
 cap_mg='Homestay business-il advance payment system engane kondovaram ennu nokkam. Double booking ozhivakkan ithu nallatha. Ee karyam share cheyyoo.')

duo('bkd226', 'salon', 'B', 'shop', 'പുതിയ കട തുടങ്ങുന്നവർക്ക്\nബുക്കിംഗ് സിസ്റ്റം വേണോ?', [('A', 'wide', 'സുരേഷേ, പുതിയ സലൂൺ തുടങ്ങുകയാണ്, തുടക്കത്തിലേ ബുക്കിംഗ് സിസ്റ്റം വേണോ?'), ('V', 'V', 'ബിനൂ, വേണം, തുടക്കം മുതലേ കസ്റ്റമർ ഡാറ്റയും സമയവും കൃത്യമായി മാനേജ് ചെയ്യാം.'), ('A', 'A', 'ഇതിന് വലിയ ചിലവ് വരുമോ?'), ('V', 'wide', 'നിങ്ങൾ തിരഞ്ഞെടുക്കുന്ന ഫീച്ചറുകൾക്ക് അനുസരിച്ചായിരിക്കും ഇതിന്റെ ചിലവ് വരുന്നത്.'), ('V', 'V', 'സ്റ്റാഫ് കലണ്ടറുകൾ ഇതിൽ സെറ്റ് ചെയ്താൽ തിരക്ക് ഒഴിവാക്കാൻ സാധിക്കും.'), ('A', 'wide', 'ഇതൊരു ഉപകാരപ്രദമായ അറിവാണ്.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='പുതിയ സലൂൺ തുടങ്ങുന്നവർക്ക് ഒരു ബുക്കിംഗ് സിസ്റ്റം എത്രത്തോളം പ്രധാനമാണ് എന്ന് നോക്കാം. തിരക്ക് ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is a booking system necessary for a new salon? Learn how it helps manage staff and customers from day one. Send this to a friend starting a new business.',
 cap_mg='Puthiya salon thudangunnavarkku booking system enthinu? Thirakku ozhivakkan ithu sahayikkum. Puthiya business thudangunna suhruthinu ithu ayachu kodukkoo.')

