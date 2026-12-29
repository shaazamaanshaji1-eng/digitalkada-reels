# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd244', 'small_shop', 'B', 'teashop', 'ബൗട്ടീക്ക് ഷോപ്പ് ഉടമ ചോദിച്ച സംശയം', [('A', 'wide', 'വിഷ്ണൂ, ഒരു ഓൺലൈൻ ഷോപ്പിന് ആപ്പ് വേണോ എന്ന് ചോദിച്ചു വരുന്നുണ്ട്.'), ('V', 'V', 'അനൂ, എല്ലാവർക്കും ആപ്പ് വേണമെന്നില്ല, പിഡബ്ല്യുഎ വളരെ എളുപ്പമാണ്.'), ('A', 'A', 'ചിലവ് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'പദ്ധതിയുടെ ഫീച്ചറുകളും പേജുകളും അനുസരിച്ച് ഇത് മാറും.'), ('V', 'V', 'ആദ്യം ആവശ്യങ്ങൾ എന്തൊക്കെ എന്ന് ഡെവലപ്പറോടു വ്യക്തമായി ചോദിക്കുക.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ബിസിനസ് ആവശ്യങ്ങൾ\nഅറിഞ്ഞ് മാത്രം ചെയ്യുക', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ബിസിനസിന് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ എന്ന് സംശയിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ അഭിപ്രായം താഴെ പറയൂ.',
 cap_en='Send this to friends who are confused about whether their business needs an app or a website. Leave your thoughts below.',
 cap_mg='Business-ku app venama website venama ennu doubt ulla unga friends-ku ithu send pannunga. Ungalude thoughts enna?')
