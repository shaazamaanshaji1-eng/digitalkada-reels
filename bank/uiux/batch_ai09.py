# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd039', 'startup_founder', 'B', 'office', 'യു ഐ യും യു എക്സും തമ്മിൽ എന്ത്?', [('A', 'wide', 'രാഹുലേ, സ്ക്രീൻ കാണാൻ ഭംഗിയുള്ളത് യു ഐ.'), ('V', 'V', 'നേഹേ, കാര്യങ്ങൾ എളുപ്പത്തിൽ നടക്കുന്നത് യു എക്സ്.'), ('A', 'A', 'രണ്ടും കൂട്ടിയുള്ളതാണ് നല്ല ഡിസൈൻ.'), ('V', 'wide', 'ഭംഗി മാത്രം പോരാ, എളുപ്പവും വേണം.')],
 'രണ്ടും വേണം\nനല്ല ആപ്പിന്', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഡിജിറ്റൽ ബിസിനസ്സിൽ യു ഐ യു എക്സ് പ്രാധാന്യം എന്താണ്? നിങ്ങളുടെ ആപ്പിന്റെ ഡിസൈൻ എങ്ങനെ വേണം?',
 cap_en='What is the difference between UI and UX for your app? How does design impact your digital business?',
 cap_mg='Digital business-il UI, UX difference enthanu? Ningalude app design eppadi irakkanam?')
