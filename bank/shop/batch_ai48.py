# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt208', 'boutique', 'B', 'shop', '3 കാര്യം: സ്വന്തം വെബ്സൈറ്റ് തുടങ്ങാൻ', [('A', 'wide', 'സുരേഷേ, ബൂട്ടീക് തുടങ്ങാൻ സ്വന്തം വെബ്സൈറ്റ് വേണം.'), ('V', 'V', 'ബിനൂ, ഉടമസ്ഥതയും ബ്രാൻഡും സ്വന്തമായി നിലനിർത്താൻ.'), ('A', 'A', 'മറ്റൊരു പ്ലാറ്റ്ഫോം പോരേ?'), ('V', 'wide', 'അവിടെ അവരുടെ ചട്ടങ്ങളും കമ്മീഷനുമാണ്.'), ('V', 'V', 'ഫോട്ടോയും വിലയും സ്റ്റോക്കും കൃത്യമായി നൽകുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ ശ്രദ്ധിക്കാം.')],
 'സ്വന്തം ബ്രാൻഡ്\nവളർത്താം', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ബൂട്ടീക് ബിസിനസിനായി സ്വന്തം വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബ്രാൻഡ് വളർത്താൻ ഇത് സഹായിക്കും.',
 cap_en='Important factors to consider when starting your own website for a boutique business.',
 cap_mg='Boutique business-nu own website thudangumbol sredhikkenda karyangal. Brand valarthan ithu sahayamakum.')
