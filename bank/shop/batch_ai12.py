# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd058', 'home_baker', 'A', 'home', 'സ്വന്തം വെബ്സൈറ്റോ ആമസോൺ ആണോ നല്ലത്?', [('A', 'wide', 'അരുണേ, സ്വന്തം സൈറ്റിൽ കസ്റ്റമർ നമ്മുടേതാണ്.'), ('V', 'V', 'സ്നേഹേ, ആമസോണിൽ അവരുടെ നിയമങ്ങൾ ആണ്.'), ('A', 'A', 'രണ്ടിനും അതിന്റേതായ ഗുണങ്ങളുണ്ട്.'), ('V', 'wide', 'വിലയും ഫീച്ചറും ചോദിച്ചു മനസിലാക്കൂ.')],
 'കസ്റ്റമർ ആര് വേണം\nഎന്ന് നിങ്ങൾ തീരുമാനിക്കുക', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ് പ്ലേസ് വേണോ?',
 cap_en='Own website or marketplace for your products?',
 cap_mg='Own website aano marketplace aano nallathu?')
