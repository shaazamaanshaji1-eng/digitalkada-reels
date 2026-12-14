# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd047', 'domain_lost', 'B', 'cafe', 'ഡൊമെയ്ൻ ഡെവലപ്പർ ഇന്റ പേരിൽ ആണോ?', [('A', 'wide', 'റോഷാ, പലരും ഡൊമെയ്ൻ സ്വന്തം പേരിൽ അല്ല രജിസ്റ്റർ ചെയ്യുന്നത്.'), ('V', 'V', 'ആൽവിനേ, പിന്നീട് മാറ്റങ്ങൾ വരുത്താൻ ബുദ്ധിമുട്ട് വരാം.'), ('A', 'A', 'ബിസിനസ് ഉടമയുടെ പേരിൽ തന്നെ ഡൊമെയ്ൻ വാങ്ങുക.'), ('V', 'wide', 'ഉടമസ്ഥാവകാശം എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ വേണം.')],
 'നിയന്ത്രണം എപ്പോഴും\nനിങ്ങളുടെ കയ്യിൽ.', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ നിങ്ങളുടെ സ്വന്തം പേരിൽ തന്നെയാണോ രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത്? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is your domain registered in your own name? Send this to your business friends.',
 cap_mg='Domain ningalude swantham peril thanneyaano register cheythirikkunnathu? Ithu ningalude business friendsnu ayachu kodukku.')

duo('dmt048', 'new_business', 'A', 'teashop', '3 കാര്യം: വെബ്സൈറ്റും ഹോസ്റ്റിംഗും', [('A', 'wide', 'വിഷ്ണൂ, ഡൊമെയ്ൻ എന്നത് വിലാസവും ഹോസ്റ്റിംഗ് വീടുമാണ്.'), ('V', 'V', 'അനൂ, രണ്ടും രണ്ടായാണ് പ്രവർത്തിക്കുന്നത്.'), ('A', 'A', 'രണ്ടിന്റെയും കാലാവധി കൃത്യമായി നോക്കണം.'), ('V', 'wide', 'ബിസിനസ് സുരക്ഷയ്ക്ക് ഇത് അത്യാവശ്യമാണ്.')],
 'രണ്ടും രണ്ടാണ്\nതിരിച്ചറിയുക.', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റും ഹോസ്റ്റിംഗും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the difference between domain and hosting? Send this to your business friends.',
 cap_mg='Websiteum hostingum thammilulla vyathyasam enthanennariyamo? Ithu ningalude business friendsnu ayachu kodukku.')
