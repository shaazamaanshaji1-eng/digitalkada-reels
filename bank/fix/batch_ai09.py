# fix: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd038', 'old_website', 'A', 'classroom', 'ഡൊമെയ്ൻ ലോഗിൻ നിങ്ങളുടെ കയ്യിലാണോ?', [('A', 'wide', 'ആദർശേ, മുൻപ് ചെയ്ത ഡെവലപ്പർ മാറിപ്പോയോ?'), ('V', 'V', 'നിമ്മീ, അപ്പോൾ ലോഗിൻ ആരുടെ കയ്യിലാണ്?'), ('A', 'A', 'അഡ്മിൻ ആക്സസ് നമ്മൾ തന്നെ വേണം.'), ('V', 'wide', 'ഡൊമെയ്ൻ വിവരങ്ങൾ സൂക്ഷിക്കുക.')],
 'സ്വന്തം ലോഗിൻ കയ്യിൽ\nഎപ്പോഴും ഉണ്ടായിരിക്കണം', topics.CTAS['fix'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിന്റെയും ഡൊമെയ്ന്റെയും അഡ്മിൻ ലോഗിൻ നിങ്ങളുടെ കയ്യിലുണ്ടോ?',
 cap_en='Do you have the admin login access to your own website?',
 cap_mg='Website domain login ningalude kayyil thanne undo? Nokku.')

