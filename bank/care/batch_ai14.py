# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd061', 'new_business', 'A', 'office', 'ബിസിനസ് ഇമെയിൽ ഐഡി വേണോ?\nഇപ്പോൾ തന്നെ പരിശോധിക്കൂ.', [('A', 'wide', 'രാഹുലേ, ബിസിനസിന് ജിമെയിൽ പോലെയുള്ളവ പോരെ,\nഎന്തിനാണ് സ്വന്തം പേരിൽ ഇമെയിൽ?'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ വെബ്സൈറ്റ് പേര് വരുന്ന ഇമെയിൽ\nഉപയോഗിച്ചാൽ ആളുകൾക്ക് വിശ്വാസം കൂടും.'), ('A', 'A', 'അത് വെബ്സൈറ്റ് ഡൊമെയ്ൻ വഴിയാണോ കിട്ടുന്നത്?'), ('V', 'wide', 'അതെ, നിങ്ങളുടെ ഡൊമെയ്ൻ പേര് വെച്ച്\nയൂസർനെയിം ഉണ്ടാക്കാം.'), ('V', 'V', 'ഇത് വർഷം തോറും പുതുക്കേണ്ടി വരും,\nഅതിന്റെ തീയതി ഓർത്തു വെക്കണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇത് സെറ്റപ്പ് ചെയ്തോളാം.')],
 'സ്വന്തം ഇമെയിൽ\nവിശ്വാസം കൂട്ടും', topics.CTAS['care'][0], theme='faq',
 cap_ml='ബിസിനസ് ആവശ്യങ്ങൾക്ക് സ്വന്തം ഡൊമെയ്ൻ ഇമെയിൽ ഉപയോഗിക്കുന്നത് നല്ലതാണ്. ഇത് ഉപഭോക്താക്കൾക്കിടയിൽ നല്ല മതിപ്പുണ്ടാക്കും. നിങ്ങളുടെ ബിസിനസിന് ഇത്തരം ഇമെയിൽ ഐഡി ഉണ്ടോ?',
 cap_en='Using a custom domain email for business builds strong customer trust. Have you set up your business email yet?',
 cap_mg='Business-നു സ്വന്തം domain email ഉപയോഗിക്കുന്നത് നല്ലതാണ്. Customers-ഇടയിൽ trust കൂട്ടാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ business-നു ഇതുണ്ടോ?')

duo('dmt066', 'old_website', 'A', 'teashop', '3 കാര്യം: വെബ്സൈറ്റ് മെയിന്റ്നൻസ്\nകൃത്യമായി ചെയ്യേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഉണ്ടാക്കി കഴിഞ്ഞാൽ\nപിന്നെ എന്തിനാണ് മെയിന്റ്നൻസ്?'), ('V', 'V', 'അനൂ, അപ്ഡേറ്റുകൾ ചെയ്യാനും, ലിങ്കുകൾ\nതെറ്റാതെ നോക്കാനും ഇത് വേണം.'), ('A', 'A', 'അത് എപ്പോഴൊക്കെയാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'മാസം തോറുമോ അല്ലെങ്കിൽ ആവശ്യത്തിന്\nഅനുസരിച്ചോ ഇത് ചെയ്യാവുന്നതാണ്.'), ('V', 'V', 'സുരക്ഷാ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ\nഇത് തീർച്ചയായും സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ എന്റെ സൈറ്റിന്റെ കാര്യങ്ങൾ\nഇന്ന് തന്നെ പരിശോധിക്കാം.')],
 'മെയിന്റ്നൻസ് ഉണ്ടെങ്കിൽ\nസൈറ്റ് സുരക്ഷിതമായിരിക്കും', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് നല്ല രീതിയിൽ പ്രവർത്തിക്കാൻ മെയിന്റ്നൻസ് അത്യാവശ്യമാണ്. ചെറിയ മാറ്റങ്ങളും അപ്ഡേറ്റുകളും കൃത്യമായി ചെയ്യുക. നിങ്ങളുടെ സൈറ്റ് അപ്ഡേറ്റ് ചെയ്യാറുണ്ടോ?',
 cap_en='Regular maintenance is essential to keep your website running smoothly. Handle updates and fixes on time. Do you maintain your site?',
 cap_mg='Website smooth ആയി run ചെയ്യാൻ maintenance വേണം. Updates ഉം fixes ഉം time-ൽ ചെയ്യണം. നിങ്ങൾ maintenance നോക്കാറുണ്ടോ?')

