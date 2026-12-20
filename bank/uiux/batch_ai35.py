# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd164', 'app_owner', 'A', 'office', 'യുഐയും യുഎക്സും വ്യത്യാസം അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ പുതിയ ആപ്പിൽ യുഐയും യുഎക്സും ഒന്നാണോ സാർ?'), ('V', 'V', 'നേഹേ, അല്ല, യുഐ എന്നാൽ കാണുന്ന ഡിസൈൻ, യുഎക്സ് എന്നാൽ ഉപയോഗിക്കാനുള്ള എളുപ്പമാണ്.'), ('A', 'A', 'അത് മനസ്സിലായില്ല, ഒരു ഉദാഹരണം പറയാമോ?'), ('V', 'wide', 'നല്ല നിറമുള്ള ബട്ടൺ കാണുന്നത് യുഐ, അത് ഞെക്കുമ്പോൾ പെട്ടെന്ന് കാര്യം നടക്കുന്നത് യുഎക്സ്.'), ('V', 'V', 'ഉപയോഗിക്കാൻ പാടാണെങ്കിൽ ആളുകൾ ആപ്പ് ഫോണിൽ നിന്ന് ഒഴിവാക്കും.'), ('A', 'wide', 'അപ്പൊ രണ്ടും നന്നായി ശ്രദ്ധിക്കണം അല്ലേ?')],
 'ഡിസൈൻ മാത്രം പോരാ\nഉപയോഗവും എളുപ്പമാകണം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ആപ്പിൽ യുഐയും യുഎക്സും ശരിയാണോ എന്ന് നോക്കൂ. കാണാൻ ഭംഗി മാത്രം പോരാ, ഉപയോഗിക്കാനും എളുപ്പമായിരിക്കണം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn the main difference between UI and UX for your app. UI is how it looks, UX is how easy it is to use. Is your app simple enough for everyone?',
 cap_mg='Ningalude app-il UI-um UX-um sariyaano noku. Kaanan bhangi mathram pora, upayogikanaum eluppamayirikanam. Ningalude suhruthukalku ithu ayachu kodukoo.')

duo('uxd168', 'app_owner', 'B', 'hotellobby', 'ആപ്പ് ഡിസൈനിൽ ഈ തെറ്റ് പറ്റാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, എന്റെ ഫോണിൽ ബട്ടണുകൾ ഒന്നും കാണാൻ പറ്റുന്നില്ലല്ലോ സാർ.'), ('V', 'V', 'നീതൂ, ചെറിയ ഫോണുകളിൽ നോക്കുമ്പോൾ ടെക്സ്റ്റും ബട്ടണും വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'ഇത് വലിയ ഫോണിൽ ശരിയായിരുന്നല്ലോ?'), ('V', 'wide', 'എല്ലാ തരം സ്ക്രീനുകളിലും ഡിസൈൻ ഒരുപോലെ വ്യക്തമാകാൻ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഇത് ചെയ്യാതിരുന്നാൽ ആളുകൾ ആപ്പ് ഉപയോഗിക്കുന്നത് നിർത്തും.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ മാറ്റം വരുത്താം.')],
 'എല്ലാ ഫോണിലും വ്യക്തത\nഅതാണ് നല്ല ഡിസൈൻ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='വലിയ സ്ക്രീനിൽ മാത്രം പോരാ, ചെറിയ ഫോണുകളിലും ആപ്പ് സുഗമമായി പ്രവർത്തിക്കണം. സ്ക്രീൻ വലുപ്പം മാറി വരുമ്പോൾ വ്യക്തത കുറയരുത്. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Your app design must work smoothly on smaller phone screens too, not just on larger flagship devices. Keep readability high. Send this to a friend starting a shop.',
 cap_mg='Valiya screen-il mathram pora, cheriya phonukalilum app sugamaayi pravarthikanam. Screen valuppam maari varumbol vyakthatha kurayaruthu. Puthiya kada thudangunna suhruthinu ithu ayachu kodukoo.')
