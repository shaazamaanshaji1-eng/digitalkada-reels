# fix: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxt029', 'no_mobile_view', 'A', 'classroom', '3 കാര്യം: മൊബൈൽ വെബ്സൈറ്റ് ഹെൽത്ത്', [('A', 'wide', 'ആദർശേ, ഫോണിൽ സൈറ്റ് ശരിയായി കാണുന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ബട്ടണുകൾ എല്ലാം പ്രവർത്തിക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഫോൺ നമ്പറും അഡ്രസും കറക്റ്റ് ആണോ?'), ('V', 'wide', 'ഇവയെല്ലാം കൃത്യമായി പരിശോധിക്കുക.')],
 'മൊബൈൽ വ്യൂ നോക്കൂ,\nകസ്റ്റമേഴ്സിനെ കൂട്ടൂ', topics.CTAS['fix'][0], theme='tip',
 cap_ml='മൊബൈലിൽ വെബ്സൈറ്റ് ശരിയായി കാണുന്നുണ്ടോ എന്ന് പരിശോധിക്കാൻ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഇത്തരം വിവരങ്ങൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en='Check these 3 things to ensure your mobile website looks and works properly. Follow for more business tips.',
 cap_mg='Mobile-il website sariyayi kaanunnundo ennu parishodhikkാൻ 3 kaaryangal shraddhikkuka. Ithunthaanennu nokkaam.')

duo('fxd031', 'old_website', 'A', 'teashop', 'പഴയ ഡെവലപ്പർ പോയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'വിഷ്ണൂ, ലോഗിൻ ഡീറ്റെയിൽസ് നിങ്ങളുടെ കയ്യിലുണ്ടോ?'), ('V', 'V', 'അനൂ, ഇല്ലെങ്കിൽ പിന്നീട് പണിയാകും.'), ('A', 'A', 'ഡൊമെയ്ൻ നിങ്ങളുടെ പേരിൽ ആയിരിക്കണം.'), ('V', 'wide', 'എല്ലാം സ്വന്തം നിയന്ത്രണത്തിൽ വെക്കുക.')],
 'ഡൊമെയ്ൻ കയ്യിലുള്ളത്,\nഏറ്റവും സുരക്ഷിതം', topics.CTAS['fix'][0], theme='new',
 cap_ml='പഴയ ഡെവലപ്പർ മാറിപ്പോയാൽ വെബ്സൈറ്റ് ആരുടെ കയ്യിലാണ്? ഡൊമെയ്ൻ കൺട്രോൾ സ്വന്തമായിരിക്കേണ്ടതിന്റെ പ്രാധാന്യം മനസ്സിലാക്കൂ.',
 cap_en='Do you have the login to your own website domain? Make sure you own your digital assets completely.',
 cap_mg='Pazhaya developer poyaal login ningalude kayyil undo? Domain control ninte kayyil thanneyirikkanam.')

