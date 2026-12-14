# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd054', 'old_website', 'B', 'cafe', 'Website backup undo?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റ് ബാക്ക്അപ്പ് എപ്പോഴെങ്കിലും എടുത്തിട്ടുണ്ടോ?'), ('V', 'V', 'ആൽവിനേ, അതൊക്കെ ഡെവലപ്പർ നോക്കുമല്ലോ അല്ലേ?'), ('A', 'A', 'എല്ലാ ഡെവലപ്പറും അത് ചെയ്യണമെന്നില്ല, ചോദിച്ചറിയണം.'), ('V', 'wide', 'സൈറ്റ് ഡൗൺ ആയാൽ ഡാറ്റ കിട്ടാൻ ബാക്ക്അപ്പ് വേണം.')],
 'ബാക്ക്അപ്പ് ഇല്ലെങ്കിൽ\nവിവരങ്ങൾ നഷ്ടപ്പെടും', topics.CTAS['care'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ബാക്ക്അപ്പ് കൃത്യമായി എടുക്കുന്നുണ്ടോ? എവിടെയാണ് നിങ്ങളുടെ ഡാറ്റ സൂക്ഷിക്കുന്നത് എന്ന് അറിഞ്ഞിരിക്കുക.',
 cap_en='Do you have a website backup ready? Always know where your site data is stored.',
 cap_mg='Website backup undoda? Evideyanu ningalude data sookshikkunnathu ennu arinjirikkanam.')
