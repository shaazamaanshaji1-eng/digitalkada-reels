# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd335', 'home_baker', 'A', 'home', 'ഓൺ വെയ്ബ്സൈറ്റോ ആമസോൺ ആണോ നല്ലത്?', [('A', 'wide', 'അരുണേ, സ്വന്തം വെബ്സൈറ്റോ അതോ ആമസോൺ ആണോ നല്ലത്?'), ('V', 'V', 'സ്നേഹേ, സ്വന്തം സൈറ്റിൽ കസ്റ്റമേഴ്\u200cസ് നിങ്ങളുടെ സ്വന്തമാകും.'), ('A', 'A', 'മറ്റേതിൽ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'അവിടെ അവരുടെ നിയമങ്ങളും കമ്മീഷനുമാണ്.'), ('V', 'V', 'നിങ്ങളുടെ ബ്രാൻഡ് വളരാൻ സ്വന്തം സൈറ്റ് നല്ലതാണ്.'), ('A', 'wide', 'ഞാൻ സ്വന്തം സൈറ്റ് തന്നെ നോക്കാം.')],
 'സ്വന്തം സൈറ്റ്\nസ്വന്തം കസ്റ്റമർ', topics.CTAS['shop'][0], theme='new',
 cap_ml='സ്വന്തം വെബ്സൈറ്റോ അതോ മാർക്കറ്റ്പ്ലേസോ ആണോ നല്ലത്? സ്വന്തം സൈറ്റിൽ കസ്റ്റമേഴ്സ് നിങ്ങളുടെ ബ്രാൻഡിന്റെ ഭാഗമാകുന്നു. നിങ്ങൾ ഏതാണ് തിരഞ്ഞെടുക്കുന്നത്?',
 cap_en='Is your own website or a marketplace better? Your own site gives you your own customers and brand. Which one do you choose?',
 cap_mg='Swantham websiteo atho marketplace aanu nallathu? Swantham siteil customers ningalude brandinte bhagamakunnu.')
