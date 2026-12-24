# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd191', 'busy_owner', 'A', 'office', 'AI കൊണ്ട് ദിവസവും പോസ്റ്റ് ചെയ്യാം,\nപക്ഷേ എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, എല്ലാ ദിവസവും പേജിൽ പോസ്റ്റ് ഇടാൻ\nസമയം കിട്ടുന്നില്ല.'), ('V', 'V', 'നേഹേ, എഐ ടൂളുകൾ ഉപയോഗിച്ച് കണ്ടന്റ് തയാറാക്കി\nഷെഡ്യൂൾ ചെയ്യാൻ പറ്റും.'), ('A', 'A', 'അതൊക്കെ തനിയെ നടക്കുമോ?'), ('V', 'wide', 'കണ്ടന്റുകൾ മുൻകൂട്ടി പ്ലാൻ ചെയ്താൽ\nകൃത്യമായി പോസ്റ്റ് ചെയ്യാൻ സിസ്റ്റം ഉണ്ട്.'), ('V', 'V', 'പക്ഷേ നിയമങ്ങളും നിലവാരവും\nനമ്മൾ തന്നെ നിശ്ചയിക്കണം.'), ('A', 'wide', 'ഇത് എനിക്ക് സമയം ലാഭിക്കാൻ\nവളരെ സഹായിക്കും.')],
 'കൃത്യമായ പ്ലാൻ\nസമയം ലാഭിക്കും', topics.CTAS['aic'][0], theme='new',
 cap_ml='ബിസിനസ് തിരക്കുകൾക്കിടയിൽ ദിവസവും പോസ്റ്റ് ചെയ്യുക എളുപ്പമല്ല. എഐ സിസ്റ്റം ഇതിന് എങ്ങനെ സഹായിക്കുമെന്ന് നോക്കൂ.',
 cap_en='Busy with business and no time to post daily? See how AI content systems can help save time.',
 cap_mg='Business thirakkukalkidayil divasavum post cheyyuka eluppamalla. AI system ithinu engane sahajikkumennu nookku.')

duo('acd192', 'agency', 'A', 'hotellobby', 'എഐ ഗ്രാഫിക്സ് തനിയെ വരുമ്പോൾ\nഎന്ത് ശ്രദ്ധിക്കണം?', [('A', 'wide', 'ജെയ്സൺ, എഐ വഴി ഗ്രാഫിക്സും പോസ്റ്റുകളും\nതനിയെ ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നീതൂ, തീർച്ചയായും, ഡിസൈൻ ആശയങ്ങളും\nചിത്രങ്ങളും എഐ തരും.'), ('A', 'A', 'അത് പേജിന് അനുയോജ്യമാണോ?'), ('V', 'wide', 'നമ്മുടെ ബ്രാണ്ടിന്റെ സ്റ്റൈൽ\nഅതിന് പറഞ്ഞു കൊടുക്കണം.'), ('V', 'V', 'ഇല്ലെങ്കിൽ എല്ലാ പേജിലും\nഒരേപോലെയുള്ള ചിത്രങ്ങൾ വരും.'), ('A', 'wide', 'ബ്രാണ്ടിന്റെ തനിമ നിലനിർത്താൻ\nഇത് ശ്രദ്ധിക്കണം.')],
 'ബ്രാണ്ടിന്റെ തനിമ\nപ്രധാനം', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ ഉപയോഗിച്ച് ഗ്രാഫിക്സ് തയാറാക്കുമ്പോൾ ബ്രാണ്ടിന്റെ തനിമ എങ്ങനെ നിലനിർത്താം? ഈ അബദ്ധം ഒഴിവാക്കൂ.',
 cap_en='How to maintain brand uniqueness while using AI for graphics. Avoid this common mistake.',
 cap_mg='AI upayogichu graphics thayarakkumbol brandinte thanima engane nilanirtham? Ee abaddham ozhivakku.')

duo('acd193', 'shop_owner', 'A', 'teashop', 'AI എഴുതുന്ന വിവരങ്ങൾ എല്ലാം\nസത്യമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, എഐ തരുന്ന വിവരങ്ങൾ വെച്ച്\nഉടൻ പോസ്റ്റ് ഇടാമോ?'), ('V', 'V', 'അനൂ, അത് ഒരിക്കലും ചെയ്യരുത്,\nഎഐ ചിലപ്പോൾ തെറ്റായ വിവരങ്ങൾ തരാം.'), ('A', 'A', 'അതുകൊണ്ട് എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ആശയങ്ങൾ എടുക്കാം, പക്ഷേ ഫാക്ട്സ്\nനമ്മൾ തന്നെ പരിശോധിക്കണം.'), ('V', 'V', 'വസ്തുതകൾ ഉറപ്പുവരുത്തിയ ശേഷം മാത്രം\nപ്രസിദ്ധീകരിക്കുക.'), ('A', 'wide', 'അപ്പോൾ എഐ സഹായി മാത്രമാണ്,\nതീരുമാനം നമ്മുടേത്.')],
 'വിവരങ്ങൾ എപ്പോഴും\nപരിശോധിക്കുക', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ നൽകുന്ന വിവരങ്ങൾ പൂർണ്ണമായി വിശ്വസിക്കാമോ? അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം എന്തെന്ന് നോക്കൂ.',
 cap_en='Can you fully trust information given by AI? See what you need to verify before posting.',
 cap_mg='AI nalkunna vivarangal poornamayi viswasikkamo? Arinjirikkanam pradhana karyam enthennu nookku.')
