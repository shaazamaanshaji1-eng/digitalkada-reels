# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd071', 'small_shop', 'B', 'shop', 'പ്ലേ സ്റ്റോർ ഇല്ലാതെ ഫോണിൽ ആപ്പ് വേണോ?', [('A', 'wide', 'സുരേഷേ, പ്ലേ സ്റ്റോർ ഇല്ലാതെ ഫോണിൽ ആപ്പ് പോലെ കിട്ടുമോ?'), ('V', 'V', 'ബിനൂ, അതെ, ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഹോം സ്ക്രീനിൽ ഇടാം.'), ('A', 'A', 'അത് ആപ്പ് സ്റ്റോറിൽ കയറാതെ കിട്ടുമോ?'), ('V', 'wide', 'അതേ, ഇതിന് പികെഎ അല്ലെങ്കിൽ പ്രോഗ്രസീവ് വെബ് ആപ്പ് എന്നു പറയും.'), ('V', 'V', 'ഇത് ഒരു കോഡിൽ എല്ലാ ഫോണിലും കമ്പ്യൂട്ടറിലും വർക്ക് ചെയ്യും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ നോക്കട്ടെ.')],
 'ആപ്പ് സ്റ്റോർ വഴികൾ\nഇനി മറികടക്കാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോർ ഇല്ലാതെ ആപ്പ് പോലെ വെബ്സൈറ്റ് ഹോം സ്ക്രീനിൽ ഇടാം. ഇത് എങ്ങനെ ചെയ്യാം എന്ന് നോക്കൂ.',
 cap_en='You can install a website like an app without Play Store. Check how this works.',
 cap_mg='Play Store illaathe app pole website home screen-il idaam. Ith engane cheyyaam ennu nookku.')

duo('pwd074', 'startup', 'B', 'gulfoffice', 'ആപ്പ് വേണോ പികെഎ മതിയോ?', [('A', 'wide', 'ആസിഫേ, പുതിയ സംരംഭത്തിന് നേറ്റീവ് ആപ്പ് വേണോ പികെഎ മതിയോ?'), ('V', 'V', 'ഷഹാനേ, ആദ്യം പികെഎ മതിയാകും, വലിയ ഫീച്ചറുകൾക്ക് ആപ്പ് നോക്കാം.'), ('A', 'A', 'രണ്ടും തമ്മിൽ എന്താണ് വ്യത്യാസം?'), ('V', 'wide', 'സ്റ്റോർ അപ്രൂവൽ വേണ്ടാത്തത് ഇതിന്റെ വലിയൊരു പ്ലസ് ആണ്.'), ('V', 'V', 'ഒരൊറ്റ കോഡ് മതി ഫോണിലും കമ്പ്യൂട്ടറിലും കിട്ടാൻ.'), ('A', 'wide', 'ഞാൻ ഇനി ഇതിനെക്കുറിച്ച് കൂടുതൽ പഠിക്കാം.')],
 'ചെറിയ തുടക്കങ്ങൾക്ക്\nഇത് ധാരാളമാണ്', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ആപ്പ് വേണോ പികെഎ മതിയോ എന്ന സംശയത്തിന് ഒരു ചെറിയ വഴി.',
 cap_en='A simple way to clear the doubt between app and PWA.',
 cap_mg='App veno PWA mathiyo enna samshayathinu oru cheriya vazhi.')
