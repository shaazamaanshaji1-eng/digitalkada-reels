# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbt130', 'trader', 'A', 'shop', '3 കാര്യം:\nഓണർ ദിവസവും നോക്കേണ്ട നമ്പറുകൾ', [('A', 'wide', 'സുരേഷേ, ഒരു ബിസിനസ് ഓണർ ദിവസവും ഡാഷ്ബോർഡിൽ പ്രധാനമായും എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, ആദ്യത്തേത് ആകെ നടന്ന സെയിൽസ്, രണ്ടാമത്തേത് സ്റ്റോക്കിന്റെ അളവ്.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഏറ്റവും കൂടുതൽ വിറ്റഴിഞ്ഞ ഉൽപ്പന്നങ്ങൾ ഏതൊക്കെയെന്ന് ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി അറിഞ്ഞാൽ ബിസിനസ് തീരുമാനങ്ങൾ എളുപ്പമാകും.'), ('A', 'wide', 'ശരിയാണ്, വെറുതെ കണക്ക് നോക്കുന്നതിനേക്കാൾ നല്ലത് ഇത്തരം നമ്പറുകൾ നോക്കുന്നതാണ്.')],
 'കൃത്യമായ കണക്ക്\nമികച്ച വളർച്ച', topics.CTAS['dash'][0], theme='tip',
 cap_ml='ബിസിനസ് വളർത്താൻ ഈ മൂന്ന് കാര്യങ്ങൾ ദിവസവും ശ്രദ്ധിക്കൂ. ഡാഷ്ബോർഡ് വഴി ഈ കണക്കുകൾ എളുപ്പത്തിൽ ലഭ്യമാക്കാം. നിങ്ങളുടെ അഭിപ്രായം അറിയിക്കൂ.',
 cap_en='Track these 3 key numbers daily to grow your business. A dashboard makes this data easily accessible. Share your thoughts.',
 cap_mg='Business valarthan ee moonnu karyangal divasavum shradhikkoo. Dashboard vazhi ee kanakkukal eluppathil labhyamaakkam. Ningalude abhiprayam ariyakkoo.')

duo('dbd131', 'restaurant', 'B', 'cafe', 'ഏത് ഫുഡ് ആണ് കൂടുതൽ\nവിൽക്കുന്നത് എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ഏത് വിഭവത്തിനാണ് ഡിമാൻഡ് കൂടുതൽ എന്ന് കൃത്യമായി അറിയാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'ആൽവിനേ, നിങ്ങളുടെ ബില്ലിംഗ് ഡാറ്റ ഒരു ഡാഷ്ബോർഡിൽ അനലൈസ് ചെയ്താൽ ഇത് മനസ്സിലാക്കാം.'), ('A', 'A', 'ഇതറിഞ്ഞാൽ ലാഭമുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, കൂടുതൽ വിൽക്കുന്ന ഐറ്റംസ് സ്റ്റോക്ക് ചെയ്യാനും വേസ്റ്റ് കുറയ്ക്കാനും സാധിക്കും.'), ('V', 'V', 'ദിവസേനയുള്ള ട്രെൻഡ് നോക്കി മെനുവിൽ മാറ്റങ്ങൾ വരുത്താനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'അപ്പോൾ വെറുതെ ഊഹിച്ചു സാധനങ്ങൾ വാങ്ങേണ്ടി വരില്ലല്ലോ, ഇത് കൊള്ളാം.')],
 'ഡാറ്റ നോക്കി\nമെനു തീരുമാനിക്കാം', topics.CTAS['dash'][0], theme='new',
 cap_ml='റസ്റ്റോറന്റ് ബിസിനസ്സിലെ നഷ്ടം കുറയ്ക്കാൻ ഏത് വിഭവമാണ് കൂടുതൽ വിൽക്കുന്നതെന്ന് അറിയണം. സ്മാർട്ട് ഡാഷ്ബോർഡ് ഇതിന് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Reduce losses in your restaurant by knowing your best-selling dishes. A smart dashboard can help. Message for more details.',
 cap_mg='Restaurant business-ile nashtam kuraykkan ethu vibhavamanu kooduthal vilkkunnathinu ariyanam. Smart dashboard ithinu sahayikkum. Kooduthal vivarangalkku message cheyyoo.')

duo('dbd133', 'trader', 'B', 'shop', 'ഡാഷ്ബോർഡ് ചെയ്യാൻ\nഎന്തൊക്കെ കാര്യങ്ങൾ വേണം?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയിൽ ഒരു ഡാഷ്ബോർഡ് സെറ്റ് ചെയ്യാൻ എന്തൊക്കെയാണ് വേണ്ടത്?'), ('V', 'V', 'ബിനൂ, പ്രധാനമായും നിങ്ങളുടെ കയ്യിലുള്ള ഡാറ്റ എവിടെയാണ് സൂക്ഷിച്ചിരിക്കുന്നത് എന്ന് നോക്കണം.'), ('A', 'A', 'അത് എക്സൽ ഷീറ്റിലോ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിലോ ആണെങ്കിൽ പറ്റുമോ?'), ('V', 'wide', 'അതെ, ഡാറ്റയുടെ ഉറവിടം അനുസരിച്ചാണ് ഡാഷ്ബോർഡ് ഡിസൈൻ ചെയ്യുന്നത്.'), ('V', 'V', 'നിങ്ങൾക്ക് എന്തൊക്കെ വിവരങ്ങളാണ് സ്ക്രീനിൽ കാണേണ്ടത് എന്നതും പ്രധാനമാണ്.'), ('A', 'wide', 'മനസ്സിലായി, പ്ലാൻ ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ ആദ്യം തീരുമാനിക്കണം.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nനല്ല ഡാഷ്ബോർഡ്', topics.CTAS['dash'][0], theme='faq',
 cap_ml='ഒരു ഡാഷ്ബോർഡ് നിർമ്മിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ ഡാറ്റ എവിടെയാണെന്ന് മനസ്സിലാക്കണം. ആവശ്യങ്ങൾക്കനുസരിച്ച് ഇത് മാറ്റം വരുത്താം. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Before building a dashboard, identify where your data is stored. It can be customized based on your needs. Ask your doubts.',
 cap_mg='Oru dashboard nirmikkunnathinu munpu ningalude data evideyanennu manassilaakkanam. Avashyangalkkanusarichu ithu maattam varuthaam. Samshayangal chodhikkoo.')
