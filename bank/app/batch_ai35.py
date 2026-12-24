# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd169', 'startup_founder', 'B', 'hotellobby', 'ഡെവലപ്പറെ കാണും മുൻപ് എന്ത ചോദിക്കണം?', [('A', 'wide', 'ജെയ്സൺ, ഒരു ആപ്പ് നിർമ്മിക്കാൻ ഡെവലപ്പറെ കാണുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'നീതൂ, പ്ലേ സ്റ്റോർ അക്കൗണ്ട് നിങ്ങളുടെ പേരിൽ തന്നെയാണോ എടുക്കുന്നത് എന്ന് ഉറപ്പാക്കുക.'), ('A', 'A', 'അഡ്മിൻ ആക്സസ് കാര്യങ്ങളോ?'), ('V', 'wide', 'ആപ്പിന്റെ സോഴ്സ് കോഡും അഡ്മിൻ കൺട്രോളും നിങ്ങൾക്ക് ലഭിക്കുമെന്ന് ചോദിക്കണം.'), ('V', 'V', 'ഭാവിയിലെ സെർവർ വാടകയും അപ്ഡേറ്റ് മാറ്റങ്ങളും വ്യക്തമായി മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ആദ്യം തന്നെ സംസാരിക്കാം.')],
 'കൺട്രോളും ആക്സസും\nനിങ്ങളുടെ പേരിൽ വെയ്ക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='മൊബൈൽ ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഡെവലപ്പറോടു ചോദിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. അഡ്മിൻ ആക്സസും ഓണർഷിപ്പും നിങ്ങളുടെ പേരിൽ തന്നെയെന്ന് ഉറപ്പാക്കുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Important questions to ask your developer before building a mobile app. Ensure you retain admin control and account ownership. Send this to a friend starting a business.',
 cap_mg='App thudangum munpu developer-odu chodikkenda karyangal. Ee video thudangan irikkunna koottukaaranu ayachu kodukkoo.')
