# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd247', 'website_owner', 'B', 'teashop', 'നല്ല ഡിസൈൻ എന്നാൽ വെറും കളർ മാത്രമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, നല്ല കളറുകൾ കൊടുത്താൽ വെബ്സൈറ്റ് ഡിസൈൻ സൂപ്പർ ആകില്ലേ?'), ('V', 'V', 'അനൂ, ഒരിക്കലുമില്ല, നിറങ്ങൾ കൊണ്ട് മാത്രം ഒരു ഡിസൈൻ നല്ലതാകില്ല.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ഫോണ്ടുകൾ വായിക്കാൻ കഴിയണം, ബട്ടണുകൾ കൃത്യമായി കാണണം.'), ('V', 'V', 'എല്ലാ സ്ക്രീനിലും ഒരേപോലെ വൃത്തിയായി പ്രവർത്തിക്കുന്നതാണ് ശരിയായ ഡിസൈൻ.'), ('A', 'wide', 'എന്നാൽ ഡിസൈൻ ചെയ്യുമ്പോൾ ഇതൊക്കെ ശ്രദ്ധിക്കാം!')],
 'നിറങ്ങൾ മാത്രമല്ല നല്ല ഡിസൈൻ\nഉപയോഗവും ലളിതമാകണം', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ നിറങ്ങൾക്ക് മാത്രം പ്രാധാന്യം നൽകിയാൽ മതിയോ? ലളിതമായ നാവിഗേഷനും വ്യക്തമായ ഫോണ്ടുകളും മികച്ച ഉപഭോക്തൃ അനുഭവം നൽകുന്നു. കൂടുതൽ വിവരങ്ങൾക്ക് ക്യാപ്ഷൻ വായിക്കൂ. നിങ്ങളുടെ ഡിസൈനിൽ എന്താണ് പ്രധാനം?',
 cap_en='Is good design all about colors? Clear navigation and readable fonts create the best experience for visitors. What is your priority when designing a website?',
 cap_mg='Website undaakkumbol colours-nnu maathram praadhaanyam nalkaamo? Lalithamaaya navigation-um nalla fonts-um aanu nalla experience nalkunnathu. Ningale design-il enthaanu pradhaanam?')
