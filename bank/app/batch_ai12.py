# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd065', 'startup_founder', 'A', 'cafe', 'പുതിയ ആപ്പ് നിർമ്മിക്കുമ്പോൾ ഇതറിയുക', [('A', 'wide', 'റോഷാ, പുതിയ സംരംഭത്തിന് ആപ്പ് ചെയ്യുമ്പോൾ ചെലവും സമയവും എങ്ങനെ അറിയാം?'), ('V', 'V', 'ആൽവിനേ, അത് ഓരോ പ്രോജക്റ്റിലെ ഫീച്ചറുകളും പേജുകളും അനുസരിച്ച് മാറിയിരിക്കും.'), ('A', 'A', 'എല്ലാ ആപ്പുകൾക്കും ഒരേ നിർമ്മാണ രീതിയാണോ?'), ('V', 'wide', 'അല്ല, ആൻഡ്രോയിഡ് അല്ലെങ്കിൽ ഐഫോൺ എന്നിവ തിരഞ്ഞെടുക്കുന്നത് അനുസരിച്ച് വ്യത്യാസപ്പെടും.'), ('V', 'V', 'ചെയ്യുന്നതിന് മുൻപ് ഈ ആവശ്യങ്ങൾ കൃത്യമായി വ്യക്തമാക്കണം.'), ('A', 'wide', 'എന്നാൽ ആവശ്യമുള്ള കാര്യങ്ങൾ ലിസ്റ്റ് ചെയ്യാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='മൊബൈൽ ആപ്പ് നിർമ്മാണത്തിന്റെ സമയവും ഫീച്ചറുകളും ഓരോ പ്രോജക്റ്റിനും വ്യത്യസ്തമാണ്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Timeline and features for mobile app development vary by project. Send this video to your friend starting a business.',
 cap_mg='Mobile app nirmmanathinte samayavum feacharukalum oro project-inum vyathyasthamannu. Puthiya business thudangunna suhruthinu ee video ayachu kodukkoo.')

duo('apt066', 'nri_business', 'B', 'teashop', '3 കാര്യം: ആപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, നാട്ടിൽ ബിസിനസ് ആപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ഒന്ന്, വെബ്സൈറ്റ് മതിയോ അതോ ആപ്പ് തന്നെ വേണോ എന്ന് ആദ്യം തീരുമാനിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, പ്ലേ സ്റ്റോർ അല്ലെങ്കിൽ ആപ്പ് സ്റ്റോർ എന്നിവയിലെ രജിസ്ട്രേഷനുകൾ മനസ്സിലാക്കുക.'), ('V', 'V', 'മൂന്ന്, തുടർച്ചയായ അപ്ഡേറ്റുകൾ നൽകാൻ പ്ലാൻ ചെയ്യുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഓർത്ത് പ്ലാൻ ചെയ്യാം.')],
 'ശരിയായ പ്ലാനിംഗ്\nആപ്പുകൾക്ക് പ്രധാനം', topics.CTAS['app'][0], theme='tip',
 cap_ml='മൊബൈൽ ആപ്പ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. വെബ്സൈറ്റ് വേണോ ആപ്പ് വേണോ എന്ന് ആദ്യം തിട്ടപ്പെടുത്തുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ?',
 cap_en='3 crucial things to consider when planning a mobile app. First decide if a website is enough. Ask your questions below?',
 cap_mg='Mobile app cheyyumbol sraddhikkenda 3 pradhana karyangal. Website veno app veno enn aadhyam thittappaduthuka. Ningalude samsayangal chodikkoo?')

