# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd303', 'nri_seller', 'B', 'gulfoffice', 'സ്വന്തം വെബ്സൈറ്റ് ആണാ അമൊസൊൻ ആണോ?', [('A', 'wide', 'ആസിഫേ, സ്വന്തം വെബ്സൈറ്റോ അതോ ആമസോൺ ആണോ നല്ലത്?'), ('V', 'V', 'ഷഹാനേ, സ്വന്തം സൈറ്റിൽ ഉപഭോക്താക്കൾ നിങ്ങളുടെ മാത്രം ബ്രാൻഡ് കാണും.'), ('A', 'A', 'മാർക്കറ്റ്പ്ലേസിൽ എന്താണ് പ്രത്യേകത?'), ('V', 'wide', 'അവിടെ അവരുടെ ട്രാഫിക് കിട്ടും എന്നാൽ അവരുടെ നിയമങ്ങളും കമ്മീഷനും ഉണ്ടാകും.'), ('V', 'V', 'ഓർഡറുകളും സ്റ്റോക്കും ദിവസവും ആര് നോക്കുമെന്ന് മുൻകൂട്ടി തീരുമാനിക്കണം.'), ('A', 'wide', 'ഞാൻ സ്വന്തം സൈറ്റിനെക്കുറിച്ച് കൂടുതൽ ആലോചിക്കാം.')],
 'സ്വന്തം വെബ്സൈറ്റ് വഴി\nനിങ്ങളുടെ ബ്രാൻഡ് വളർത്താം.', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റോ അതോ ആമസോൺ പോലുള്ള മാർക്കറ്റ്പ്ലേസോ ആണോ നല്ലത്? രണ്ടിന്റെയും ഗുണങ്ങളും ദോഷങ്ങളും മനസ്സിലാക്കി തീരുമാനിക്കുക. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം?',
 cap_en='Own website or a marketplace like Amazon? Understand the pros and cons of both before deciding. Which is best for your business?',
 cap_mg='Swantham website aano atho Amazon poleulla marketplace aano nallathu? Randinteyum gunangalum doshangalum manassilaakku.')
