# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd180', 'small_shop', 'B', 'shop', 'പിഡബ്ല്യുഎ എന്നാൽ എന്താണ് വ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, പിഡബ്ല്യുഎ എന്നാൽ എന്താണ്? ആപ്പും തമ്മിൽ വ്യത്യാസം എന്താ?'), ('V', 'V', 'ബിനൂ, ഇത് ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഫോൺ സ്ക്രീനിൽ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ പ്ലേ സ്റ്റോർ വേണമെന്നില്ലേ?'), ('V', 'wide', 'ഇല്ല, പ്ലേ സ്റ്റോർ അപ്രൂവൽ ആവശ്യമില്ല.'), ('V', 'V', 'ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരേ പോലെ ഇത് പ്രവർത്തിക്കും.'), ('A', 'wide', 'ഇത് എനിക്ക് മനസ്സിലായി, ഞാൻ നോക്കാം.')],
 'ആപ്പിന്റെ പണി കുറവാണ്\nപെട്ടെന്ന് ചെയ്യാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പിഡബ്ല്യുഎ എന്നാൽ എന്താണെന്നും ആപ്പും തമ്മിലുള്ള വ്യത്യാസവും അറിയാം. ബിസിനസിന് ഇത് എങ്ങനെ ഉപയോഗിക്കാം?\n\nഇതുപോലുള്ള വിവരങ്ങൾ അറിയാൻ സുഹൃത്തുക്കൾക്ക് പങ്കുവെക്കൂ.',
 cap_en='Understand what a PWA is and how it differs from apps. How can this help your business?\n\nShare this with friends who need to know.',
 cap_mg='PWA ennaal enthaanu, app-um thammilulla vyathyaasam arinjaalo? Ningalude business-nu ithu eppadi upayogikkaam?\n\nIthupole ulla vivarangal arinjeeda, koottukaarkku share cheyyu.')
