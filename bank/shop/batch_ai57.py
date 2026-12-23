# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd252', 'boutique', 'B', 'cafe', 'വെബ്സൈറ്റ് തുക\nനിശ്ചയിക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'റോഷാ, ഒരു ബോട്ടിക് വെബ്സൈറ്റ് ചെയ്യാൻ എന്താണ് ഇത്ര തുക വ്യത്യാസം വരുന്നത്?'), ('V', 'V', 'ആൽവിനേ, നിങ്ങൾക്ക് വേണ്ട ഫീച്ചറുകൾ അനുസരിച്ചാണ് തുകയിൽ മാറ്റം വരുന്നത്.'), ('A', 'A', 'ഫീച്ചറുകൾ എന്ന് വെച്ചാൽ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'ഉദാഹരണത്തിന് ഇൻവെന്ററി മാനേജ്മെന്റ് അല്ലെങ്കിൽ മൊബൈൽ ആപ്പ് പോലെ ഉള്ളവ.'), ('V', 'V', 'ഓരോ പ്രോജക്റ്റിലും വേണ്ട പേജുകളുടെ എണ്ണവും ഇതിനെ ബാധിക്കും.'), ('A', 'wide', 'ശരിയാണ്, അപ്പോൾ കൃത്യമായ ആവശ്യങ്ങൾ ആദ്യം പറയണം അല്ലേ?')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച്\nതുക മാറും', topics.CTAS['shop'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മാണത്തിന് മുൻപ് നിങ്ങളുടെ ആവശ്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്യുക. ഓരോ ഫീച്ചറുകളും തുകയെ എങ്ങനെ ബാധിക്കുമെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Website costs vary based on the features you need. Plan your requirements clearly before starting. Send this to a friend.',
 cap_mg='Website thudangumbol athinte features anusarichu maathrame budget theerumanikkaan pattu. Ee video oru koottukaaranu ayachu kodukkoo.')

