# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd261', 'restaurant', 'B', 'cafe', 'ആപ്പ് വേണോ PWA മതിയോ ബിസിനസിന്?', [('A', 'wide', 'റോഷാ, എന്റെ റെസ്റ്റോറന്റിന് പുതിയ ആപ്പ് ചെയ്യണോ അതോ PWA മതിയോ?'), ('V', 'V', 'ആൽവിനേ, ചെറിയ ഓർഡറിംഗിനും മെനു കാണിക്കാനും PWA തന്നെയാണ് ഏറ്റവും നല്ലത്.'), ('A', 'A', 'ആപ്പ് ഉണ്ടാക്കുന്നതിനേക്കാൾ എന്താണ് ലാഭം?'), ('V', 'wide', 'ഫോണിൽ സ്പേസ് കുറവ് മതി, കസ്റ്റമർക്ക് ഡൗൺലോഡ് ചെയ്യാനും മടി കാണില്ല.'), ('V', 'V', 'ഒരൊറ്റ വെബ്സൈറ്റ് കൊണ്ട് കമ്പ്യൂട്ടറിലും ഫോണിലും എല്ലാം നടക്കും.'), ('A', 'wide', 'അനാവശ്യ ചെലവും ഒഴിവാക്കാം, ഞാൻ PWA തിരഞ്ഞെടുക്കാം!')],
 'ആപ്പ് വേണോ PWA വേണോ\nആവശ്യം അറിഞ്ഞു തിരഞ്ഞെടുക്കൂ', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ബിസിനസിന് അനുയോജ്യമായ സാങ്കേതികവിദ്യ തിരഞ്ഞെടുക്കുന്നത് ചെലവും അധ്വാനവും കുറയ്ക്കും. ആപ്പ് വേണോ PWA വേണോ എന്ന് ബിസിനസ് സ്വഭാവം നോക്കി തീരുമാനിക്കാം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Choosing the right tech for your business saves time and effort. Decide between a native app and PWA based on your business needs. Any doubts?',
 cap_mg='Business-nu anuyojyamaaya saankethikavidhya thiranjeduppath chelavum adhvaanavum kuraykkum. App venamo PWA venamo enn business swabhaavam nookki theerumaanikkam. Samshayangal undo?')
