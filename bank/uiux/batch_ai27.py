# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd124', 'website_owner', 'B', 'teashop', 'നല്ല ഡിസൈൻ എന്നാൽ വെറും കളറുകളാണോ?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റ് ഡിസൈനിൽ ആകർഷകമായ നല്ല കളറുകൾ കൊടുത്താൽ പോരേ?'), ('V', 'V', 'അനൂ, നിറങ്ങൾ മാത്രം പോരാ, ഉപഭോക്താക്കൾക്ക് വായിക്കാൻ എളുപ്പമുള്ള ഫോണ്ടും വേണം.'), ('A', 'A', 'ഫോൺ ചെറുതാണെങ്കിലും വ്യക്തമായി കാണേണ്ടേ?'), ('V', 'wide', 'അതെ, ചെറിയ ഫോണിലും സ്ക്രീൻ എളുപ്പത്തിൽ വായിക്കാൻ കഴിയണം.'), ('V', 'V', 'എല്ലാ പേജിലും ഒരേപോലെ ലേഔട്ട് കൊടുക്കുന്നതാണ് ശരിയായ രീതി.'), ('A', 'wide', 'അപ്പൊ നല്ല ഡിസൈൻ എന്നാൽ ഉപയോഗക്ഷമത കൂടിയാണ്.')],
 'നിറങ്ങൾ മാത്രമല്ല നല്ല ഡിസൈൻ\nവായിക്കാനും എളുപ്പമാകണം', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ഡിസൈൻ എന്നാൽ മനോഹരമായ നിറങ്ങൾ മാത്രമല്ല. ചെറിയ സ്ക്രീനുകളിലും വായന എളുപ്പമാകുന്നതാണ് നല്ല ഡിസൈൻ. നിങ്ങളുടെ വെബ്സൈറ്റ് ഡിസൈൻ ഫോണിൽ വ്യക്തമാണോ?',
 cap_en='Good design is more than just attractive colors. Clear typography and readable layouts on small phones matter most. Is your website readable on smartphones?',
 cap_mg='Website design ennal manoharamaaya nirangal maathramalla. Cheriya screen-ukalilum vaayana eluppamaagunnadhaanu nalla design. Ningalude website design phone-il vyakthamaano?')
