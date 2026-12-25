# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd216', 'busy_owner', 'A', 'office', 'എഐ ടൂളുകൾ ബിസിനസിൽ സുരക്ഷിതമാണോ?', [('A', 'wide', 'രാഹുലേ, എഐ ടൂളുകൾ ബിസിനസിൽ സുരക്ഷിതമാണോ?'), ('V', 'V', 'നേഹേ, തെറ്റുകൾ വരാതിരിക്കാൻ മനുഷ്യൻ്റെ നിരീക്ഷണം വേണം.'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും എഐ ചെയ്യുമല്ലോ?'), ('V', 'wide', 'ഡ്രാഫ്റ്റ് തയ്യാറാക്കാൻ മാത്രമാണ് ഇത് നല്ലത്.'), ('V', 'V', 'ഗുണനിലവാരം പരിശോധിക്കേണ്ടത് നമ്മളാണ്.'), ('A', 'wide', 'ഞാൻ ഇനി ഇത് പരിശോധിക്കാം.')],
 'എഐക്ക് ഒപ്പം\nമനുഷ്യൻ്റെ നിരീക്ഷണം', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ ടൂളുകൾ ഉപയോഗിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഗുണനിലവാരം പരിശോധിക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാം. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What to keep in mind when using AI tools? Learn how to check quality. What are your doubts?',
 cap_mg='AI tools upayogikkumbol enthokke sradhikkanam? Gunatsaram parishodhikkendathu engane enn ariyaam. Ningalude samshayangal enthokke aanu?')

duo('acd217', 'coach', 'B', 'classroom', 'എഐ പോസ്റ്റുകൾ തനിയെ പ്ലാൻ ചെയ്യാം', [('A', 'wide', 'ആദർശേ, എഐ പോസ്റ്റുകൾ തനിയെ പ്ലാൻ ചെയ്യാം'), ('V', 'V', 'നിമ്മീ, ശരിയാണ്, കൃത്യമായ നിർദ്ദേശങ്ങൾ നൽകിയാൽ മതി.'), ('A', 'A', 'എന്തൊക്കെയാണ് നൽകേണ്ടത്?'), ('V', 'wide', 'പറയാൻ പാടില്ലാത്ത കാര്യങ്ങളും പറയേണ്ട കാര്യങ്ങളും.'), ('V', 'V', 'ഇല്ലെങ്കിൽ എഐ ഒരേ കാര്യം ആവർത്തിക്കും.'), ('A', 'wide', 'ഞാൻ ഈ നിർദ്ദേശങ്ങൾ നൽകാം.')],
 'കൃത്യമായ നിർദ്ദേശങ്ങൾ\nനൽകുക', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ ഉപയോഗിച്ച് പോസ്റ്റുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ആവർത്തനം ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം? അഭിപ്രായങ്ങൾ പറയൂ.',
 cap_en='Things to note when planning posts using AI. How to avoid repetition? Share your thoughts.',
 cap_mg='AI upayogichu posts plan cheyyumbol sradhikkenda karyangal. Aavarthanam ozhivakkaan enthokke cheyyanam? Abhipraayangal parayoo.')

duo('acd219', 'agency', 'B', 'cafe', 'എഐ കണ്ടന്റിൽ പിഴവുകൾ വരാമോ?', [('A', 'wide', 'റോഷാ, എഐ കണ്ടന്റിൽ പിഴവുകൾ വരാമോ?'), ('V', 'V', 'ആൽവിനേ, തീർച്ചയായും, കൃത്യമായ റൂൾസ് ഇല്ലെങ്കിൽ തെറ്റുകൾ വരാം.'), ('A', 'A', 'ഇത് എങ്ങനെ പരിഹരിക്കാം?'), ('V', 'wide', 'എഐക്ക് എന്ത് പറയണം എന്ന് കൃത്യമായി പഠിപ്പിക്കണം.'), ('V', 'V', 'പോസ്റ്റ് ചെയ്യുന്നതിന് മുൻപ് മനുഷ്യൻ പരിശോധിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ രീതി നടപ്പിലാക്കാം.')],
 'റൂൾസ് പാലിക്കുക\nപിഴവുകൾ ഒഴിവാക്കുക', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ കണ്ടന്റിലെ പിഴവുകൾ എങ്ങനെ ഒഴിവാക്കാം? കൃത്യമായ റൂൾസ് നൽകേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. സുഹൃത്തുക്കൾക്ക് ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en="How to avoid mistakes in AI content? Let's see how to give proper rules. Share this info with friends.",
 cap_mg='AI content-ile pizhavukal engane ozhivakkaan? Krithyamaaya rules nalkendathu engane enn nokkaam. Suhruthukalkku ee vivaram പങ്കുവെക്കൂ.')

duo('acd220', 'shop_owner', 'B', 'teashop', 'എഐ വഴി ക്യാപ്ഷൻ എഴുതുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, എഐ വഴി ക്യാപ്ഷൻ എഴുതുമ്പോൾ'), ('V', 'V', 'അനൂ, സമയം വളരെധികം ലാഭിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'A', 'എന്നാൽ ഇത് ആളുകൾക്ക് മനസ്സിലാകുമോ?'), ('V', 'wide', 'നമ്മുടെ ബിസിനസ് രീതിക്ക് അനുസരിച്ച് മാറ്റങ്ങൾ വരുത്തണം.'), ('V', 'V', 'അപ്പോൾ മാത്രമേ അത് സ്വാഭാവികമായി തോന്നൂ.'), ('A', 'wide', 'ഞാൻ ഇനി അങ്ങനെ ചെയ്യാം.')],
 'മാറ്റങ്ങൾ വരുത്തുക\nസ്വാഭാവികമാക്കുക', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ വഴി ക്യാപ്ഷൻ എഴുതുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബിസിനസിന് അനുയോജ്യമായ മാറ്റങ്ങൾ വരുത്താൻ ആ പുതിയ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to note when writing captions via AI. Send this to your friend starting a new shop to help them customize it.',
 cap_mg='AI vazi caption ezhuthumbol sradhikkenda karyangal. Business-inu anuyojyamaaya maatangal വരുത്താൻ aa puthiya shop thudangunna suhruthinu ithu ayachu kodukkoo.')
