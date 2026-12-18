# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd120', 'busy_owner', 'B', 'teashop', 'എഐ ടൂളുകൾ ഉപയോഗിച്ച് സമയം ലാഭിക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ എനിക്ക് സമയമില്ല.'), ('V', 'V', 'അനൂ, എഐ ടൂളുകൾ ഉപയോഗിച്ച് കണ്ടന്റ് പ്ലാൻ ചെയ്യുന്നത് എളുപ്പമാണ്.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് ബിസിനസിൽ ശരിയാവുക?'), ('V', 'wide', 'ആദ്യം നമ്മൾ എന്തൊക്കെ പറയാൻ പാടില്ല എന്ന് എഐക്ക് പറഞ്ഞു കൊടുക്കണം.'), ('V', 'V', 'എങ്കിലേ ഒരേ കാര്യം തന്നെ വീണ്ടും വരുന്നത് തടയാൻ പറ്റൂ.'), ('A', 'wide', 'ആദ്യം ആ ബേസിക് റൂൾസ് ഞാൻ സെറ്റ് ചെയ്യാം.')],
 'റൂൾസ് ഇല്ലാത്ത എഐ\nതെറ്റുകൾ വരുത്തിയേക്കാം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='സമയം കുറവുള്ള ബിസിനസ് ഉടമകൾക്ക് എഐ കണ്ടന്റ് പ്ലാനിങ് സഹായിക്കും. പക്ഷെ റൂൾസ് ഇല്ലെങ്കിൽ ഒരേ കാര്യം ആവർത്തിക്കാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='AI content planning saves time for busy business owners. But without rules, it might repeat itself. What are your thoughts on this?',
 cap_mg='Samayam kuravulla business udamakalkku AI content planning sahayamakum. Pakse rules illenkil ore karyam aavarthikkan sadhyathayundu. Ningalude abhiprayam enthanu?')

duo('acd124', 'creator_business', 'B', 'home', 'എഐ ഗ്രാഫിക്സും പോസ്റ്റും തനിയെ വരുമോ?', [('A', 'wide', 'അരുണേ, എഐ വഴി ഗ്രാഫിക്സും പോസ്റ്റുകളും ഫുൾ തനിയെ ഉണ്ടാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, ഐഡിയും ഡിസൈനും എഐ തരും, പക്ഷെ നമ്മൾ ആവശ്യത്തിന് മാറ്റങ്ങൾ വരുത്തണം.'), ('A', 'A', 'അത് കട തുടങ്ങുന്ന എന്റെ സുഹൃത്തിന് അയച്ചു കൊടുക്കണം.'), ('V', 'wide', 'തീർച്ചയായും, പുതിയ ബിസിനസുകാർക്ക് ഇത് വലിയൊരു സഹായമാകും.'), ('V', 'V', 'എഐ ഉപയോഗിച്ച് സമയം ലാഭിക്കാൻ ഇത് മറ്റുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ അയച്ചു കൊടുക്കാം.')],
 'ഈ വിവരം കൂട്ടുകാർക്ക് അയക്കൂ\nഅവർക്ക് ഉപകാരപ്പെടും', topics.CTAS['aic'][0], theme='faq',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ. എഐ ടൂളുകൾ എങ്ങനെ സഹായിക്കുമെന്ന് അവർ അറിയട്ടെ.',
 cap_en='Send this to your friend who is starting a new business. Let them know how AI tools can help.',
 cap_mg='Puthiya business thudangunna ningalude suhruthinu ithu anachu kodukkoo. AI thoolukal engane sahayamennu avar ariyatte.')

