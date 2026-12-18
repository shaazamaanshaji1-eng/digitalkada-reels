# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd116', 'shop_owner', 'B', 'shop', 'എഐ എഴുതുന്ന കണ്ടന്റിൽ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'സുരേഷേ, എഐ ഉപയോഗിച്ച് ഷോപ്പിന്റെ പേജിലേക്ക് കണ്ടന്റ് എഴുതിക്കുമ്പോൾ എന്തെങ്കിലും പേടിക്കാനുണ്ടോ?'), ('V', 'V', 'ബിനൂ, എഐ നൽകുന്ന വിവരങ്ങൾ എപ്പോഴും കൃത്യമാകണമെന്നില്ല, അത് നമ്മൾ നേരിട്ട് പരിശോധിക്കണം.'), ('A', 'A', 'അതായത് എഐ തരുന്ന അതേപടി പോസ്റ്റ് ചെയ്യാൻ പാടില്ല എന്നാണോ?'), ('V', 'wide', 'അതെ, ബിസിനസിന്റെ രീതിയും ശൈലിയും എഐക്ക് അറിയില്ല, അതുകൊണ്ട് മാറ്റങ്ങൾ വരുത്തണം.'), ('V', 'V', 'നമ്മുടെ സേവനങ്ങളെക്കുറിച്ച് തെറ്റായ വിവരങ്ങൾ വരാതെ നോക്കാൻ ഒരു മനുഷ്യൻ പരിശോധിക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ശരിയാണ്, എഐ എഴുതിയാലും ലാസ്റ്റ് ഒരു ചെക്കിംഗ് വേണം.')],
 'എഐ കണ്ടന്റ് എപ്പോഴും\nപരിശോധിച്ച് മാത്രം ഉപയോഗിക്കുക', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ എഴുതുന്ന കണ്ടന്റ് നേരിട്ട് പോസ്റ്റ് ചെയ്യുന്നതിന് മുൻപ് ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. വിവരങ്ങളുടെ കൃത്യതയും ബിസിനസ് ശൈലിയും പരിശോധിക്കുന്നത് ഗുണകരമാകും. നിങ്ങൾ എഐ കണ്ടന്റ് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en="Always review AI-generated content before posting. Ensure accuracy and maintain your brand's unique voice for better engagement. Do you use AI for your business captions?",
 cap_mg='AI ezhuthunna content nerittu post cheyyum munpu sradhikkanam. Vivarangal krithyamano ennu parishodhikkunnathu nallathaanu. Ningal AI content upayogikkarundo?')

duo('acd117', 'creator_business', 'A', 'home', 'എഐ കൊണ്ട് എല്ലാ ദിവസവും\nപോസ്റ്റ് ചെയ്യുന്നത് എങ്ങനെ?', [('A', 'wide', 'അരുണേ, ക്രിയേറ്റർ ബിസിനസിൽ എല്ലാ ദിവസവും പുതിയ പോസ്റ്റുകൾ വരാൻ എഐ സഹായിക്കുമോ?'), ('V', 'V', 'സ്നേഹേ, സഹായിക്കും, ഒരു മാസത്തെ കണ്ടന്റ് ഐഡിയകൾ എഐ ടൂളുകൾ വഴി പെട്ടെന്ന് ഉണ്ടാക്കാം.'), ('A', 'A', 'പക്ഷേ ഓരോ ദിവസവും ഇത് ഡിസൈൻ ചെയ്യാൻ ബുദ്ധിമുട്ടല്ലേ?'), ('V', 'wide', 'ഗ്രാഫിക്സും വീഡിയോ സ്ക്രിപ്റ്റും വരെ എഐ ഉപയോഗിച്ച് ഓട്ടോമേറ്റ് ചെയ്യാൻ സാധിക്കും.'), ('V', 'V', 'നമ്മുടെ ഇൻപുട്ട് നൽകിയാൽ ബാക്കി കാര്യങ്ങൾ സിസ്റ്റം തന്നെ കൃത്യമായി ചെയ്തോളും.'), ('A', 'wide', 'സമയമില്ലെന്ന് ഇനി പരാതി പറയേണ്ടി വരില്ലല്ലോ.')],
 'എഐ ടൂളുകൾ ഉപയോഗിച്ച്\nകണ്ടന്റ് പ്ലാനിംഗ് എളുപ്പമാക്കാം', topics.CTAS['aic'][0], theme='new',
 cap_ml='കണ്ടന്റ് ക്രിയേറ്റർമാർക്കും ബിസിനസ് ഉടമകൾക്കും എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ എഐ ടൂളുകൾ വലിയ സഹായമാണ്. സമയവും അധ്വാനവും ലാഭിക്കാൻ ഇത് സഹായിക്കും. ഈ രീതി പരീക്ഷിക്കാൻ താല്പര്യമുണ്ടോ?',
 cap_en='AI tools make daily posting easy for creators and business owners. Automate your scripts and graphics to save time and stay consistent. Ready to automate your content strategy?',
 cap_mg='Content creatorsinum business ownersinum divasavum post cheyyan AI tools valiya sahayamanu. Samayavum adhwanavum labhikkan ithu sahayikkum. Ithu try cheyyan thalparyamundo?')
