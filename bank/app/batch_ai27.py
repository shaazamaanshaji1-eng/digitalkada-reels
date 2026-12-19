# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd127', 'clinic', 'A', 'hotellobby', 'ഐഫോൺ ആപ്പ് ഉണ്ടാക്കാൻ\nകൂടുതൽ കാര്യങ്ങൾ വേണോ?', [('A', 'wide', 'ജെയ്സൺ, ക്ലിനിക്കിന് വേണ്ടി ഐഫോൺ ആപ്പ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'നീതൂ, ആപ്പിൾ സ്റ്റോറിന്റെ റിവ്യൂ പ്രോസസ്സ് കുറച്ച് കർശനമാണ്.'), ('A', 'A', 'അതായത് ആപ്പ് അപ്\u200cലോഡ് ചെയ്താൽ ഉടനെ ലൈവ് ആകില്ലേ?'), ('V', 'wide', 'ഇല്ല, അവരുടെ ഗൈഡ്\u200cലൈൻസ് എല്ലാം പാലിക്കുന്നുണ്ടോ എന്ന് അവർ പരിശോധിക്കും.'), ('V', 'V', 'പിന്നെ വർഷം തോറും ഡെവലപ്പർ മെമ്പർഷിപ്പ് പുതുക്കേണ്ടി വരും.'), ('A', 'wide', 'അപ്പോൾ ഐഫോൺ ആപ്പിന് കുറച്ചധികം കാര്യങ്ങൾ നോക്കാനുണ്ട്.')],
 'ഐഫോൺ ആപ്പുകൾക്ക്\nകൂടുതൽ ശ്രദ്ധ വേണം', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഐഫോൺ ആപ്പ് നിർമ്മിക്കാൻ ഉദ്ദേശിക്കുന്നുണ്ടോ? ആപ്പിൾ സ്റ്റോറിലെ നിയമങ്ങളും ഡെവലപ്പർ മെമ്പർഷിപ്പിനെ കുറിച്ചും ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ ഇതാ. സെൻഡ് ദിസ് ടു യുവർ ഫ്രണ്ട്.',
 cap_en='Planning an iPhone app for your business? Understand the Apple App Store review process and annual membership requirements. Send this to a friend.',
 cap_mg='iPhone app nirmanathinu enthu venam? Apple Store review processine kurichum membershipine kurichum ariyan ee video kaanoo. Send this to a friend.')
