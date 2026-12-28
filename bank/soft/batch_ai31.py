# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd143', 'agency', 'A', 'cafe', 'സോഫ്റ്റ്വെയർ നൽകും മുൻപ്\nപ്രോസസ് എഴുതി വെക്കേണ്ടതുണ്ടോ?', [('A', 'wide', 'റോഷാ, ഏജൻസിയിൽ ഒരു സോഫ്റ്റ്വെയർ ചെയ്യണം, നേരിട്ട് പണി തുടങ്ങാമോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, നിലവിലുള്ള രീതികൾ ഘട്ടം ഘട്ടമായി ആദ്യം എഴുതി വെക്കണം.'), ('A', 'A', 'അത് എന്തിനാണ് അങ്ങനെ ചെയ്യുന്നത്?'), ('V', 'wide', 'ആരൊക്കെ ഉപയോഗിക്കുന്നു എന്ത് റിപ്പോർട്ട് വേണം എന്ന് അറിയാനാണ്.'), ('V', 'V', 'പ്രോസസ്സ് വ്യക്തമല്ലെങ്കിൽ സോഫ്റ്റ്വെയർ കൊണ്ട് ഉപയോഗമുണ്ടാകില്ല.'), ('A', 'wide', 'ഞാൻ ടീമിനോട് ചോദിച്ച് സ്റ്റെപ്പുകൾ കുറിച്ചു വെക്കാം.')],
 'പ്രോസസ് ആദ്യം എഴുതുക\nസോഫ്റ്റ്വെയർ കൃത്യമാക്കുക.', topics.CTAS['soft'][0], theme='new',
 cap_ml='ഒരു പുതിയ വെബ് ആപ്പ് അല്ലെങ്കിൽ സോഫ്റ്റ്വെയർ നിർമ്മിക്കുന്നതിന് മുൻപ് ബിസിനസ് പ്രോസസ്സ് എഴുതി വെക്കുന്നത് എന്തിനാണ്? കൃത്യമായ വിവരങ്ങൾ നൽകിയാൽ മാത്രമേ നല്ലൊരു ആപ്പ് ഉണ്ടാക്കാൻ സാധിക്കൂ. വ്യക്തത ലഭിക്കാൻ കൂടുതൽ വായിക്കൂ?',
 cap_en='Why should you write down your business process step by step before building a custom software? Clear operational steps save time and effort. Want to know how to structure it?',
 cap_mg='Oru puthiya web app allengil software nirmikkunnathinu munpu business process ezhuthi vekkunnathu enthinaanu? Krithyamaya vivarangal nalkiyaal mathramae nalla app undaakkaan saadhikkoo. Vyakthatha labhikkaan kooduthal vaayikkoo?')

duo('swt147', 'service_business', 'B', 'teashop', '3 കാര്യം: സ്വന്തമായി സോഫ്റ്റ്വെയർ\nനിർമ്മിക്കും മുൻപ് അറിയാൻ', [('A', 'wide', 'വിഷ്ണൂ, സ്വന്തം ബിസിനസിന് സോഫ്റ്റ്വെയർ ചെയ്യും മുൻപ് എന്തൊക്കെ അറിയണം?'), ('V', 'V', 'അനൂ, ഒന്നാമതായി, നിങ്ങളുടെ ബിസിനസ് സ്റ്റെപ്പുകൾ വ്യക്തമായി എഴുതുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ആരൊക്കെയാണ് ഇത് ദിവസവും ഉപയോഗിക്കുന്നത് എന്ന് ഉറപ്പാക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, ഉടമസ്ഥന് എന്തൊക്കെ റിപ്പോർട്ടുകൾ വേണം എന്ന് തീരുമാനിക്കുക.'), ('A', 'wide', 'ഈ 3 കാര്യങ്ങൾ ഞാൻ ആദ്യം തന്നെ കുറിച്ചെടുക്കാം.')],
 'ഈ 3 കാര്യങ്ങൾ ഓർക്കുക\nനല്ല സോഫ്റ്റ്വെയർ നിർമ്മിക്കുക.', topics.CTAS['soft'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾക്കായി സോഫ്റ്റ്വെയർ നിർമ്മിക്കുന്നതിന് മുൻപ് അറിയേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ. കടയും ഓൺലൈൻ ബിസിനസും നടത്തുന്നവർക്ക് ഇത് ഉപകാരപ്പെടും. കൂടുതൽ കാര്യങ്ങൾ അറിയാൻ പിന്തുടരൂ?',
 cap_en='3 essential things to know before creating custom software for your business operations. Keep these steps in mind for a smooth transition. Want to learn more?',
 cap_mg='Ningalude business aavashyangalkkaayi software nirmikkunnathinu munpu ariyenda pradhaanappetta 3 karyangal. Kadayum online business-um nadathunnavarkku ithu upakarappadum. Kooduthal karyangal ariyaan pinthudaroo?')

