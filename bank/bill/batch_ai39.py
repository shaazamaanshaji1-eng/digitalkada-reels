# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld184', 'service_business', 'B', 'cafe', 'ജിഎസ്ഡി ഇൻവോയ്സ് ഓൺലൈൻ ആയാൽ എന്താണ്?', [('A', 'wide', 'റോഷാ, ജിഎസ്ഡി ഇൻവോയ്സ് ഓൺലൈൻ ആയി നൽകാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആൽവിനേ, സാധുവായ ജിഎസ്ഡി ഡീറ്റെയിൽസ് കൃത്യമായി ബില്ലിൽ ചേർക്കണം.'), ('A', 'A', 'ഇത് കസ്റ്റമേഴ്സിന് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓൺലൈൻ വഴി നേരിട്ട് അയച്ചു കൊടുക്കാം.'), ('V', 'V', 'ഓട്ടോമാറ്റിക് ആയി റസീപ്റ്റും ജനറേറ്റ് ചെയ്യപ്പെടും.'), ('A', 'wide', 'വളരെ സൗകര്യപ്രദമായ ഒരു സംവിധാനമാണിത്.')],
 'ഓൺലൈൻ ജിഎസ്ഡി ഇൻവോയ്സ്\nബില്ലിംഗ് ലളിതമാക്കും', topics.CTAS['bill'][0], theme='new',
 cap_ml='ജിഎസ്ഡി ഇൻവോയ്സ് ഓൺലൈൻ ആയി നൽകുന്നത് എങ്ങനെയെന്ന് നോക്കാം. കസ്റ്റമേഴ്സിന് കൃത്യമായ വിവരങ്ങളോടെ ബിൽ നൽകാൻ ഇത് സഹായിക്കും.',
 cap_en="Let's see how to give GST invoices online. It helps give bills with accurate info to customers.",
 cap_mg='GST invoice online ayi nalkunnathu engane ennu nokkam. Kastamarkku kuthyathaya vivarangalode bill nalkan ithu sahayamakkum.')
