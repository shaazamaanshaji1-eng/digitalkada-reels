# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt199', 'handmade_seller', 'B', 'teashop', '3 കാര്യം: ഓൺലൈൻ സൈറ്റ്\nആരംഭിക്കും മുൻപ് ചിന്തിക്കേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈൻ വിൽപനയ്ക്കായി സൈറ്റ് ഉണ്ടാക്കും മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഏവ?'), ('V', 'V', 'അനൂ, ഒന്നാമതായി പ്രൊഡക്റ്റ് ഫോട്ടോകളും കൃത്യമായ സ്റ്റോക്ക് വിവരങ്ങളും തയ്യാറാക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത് കെവൈസി പൂർത്തിയാക്കിയ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'മൂന്നാമത് ദിവസവും ഓർഡറുകൾ ആര് കൈകാര്യം ചെയ്യുമെന്ന് തീരുമാനിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഈ 3 കാര്യങ്ങളും പ്ലാൻ ചെയ്ത് തുടങ്ങാം.')],
 'ശരിയായ പ്ലാനിങ് ഉണ്ടെങ്കിൽ\nഓൺലൈൻ വിൽപന എളുപ്പമാകും', topics.CTAS['shop'][0], theme='tip',
 cap_ml='3 കാര്യം: ഓൺലൈൻ സൈറ്റ് ആരംഭിക്കുന്നതിന് മുൻപ് പ്രൊഡക്റ്റ് ഫോട്ടോകൾ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ, ഡെലിവറി നിർവ്വഹണം എന്നിവ പ്ലാൻ ചെയ്യുക. കൂടുതൽ അറിയാൻ ഷോപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to consider before launching an online site: product photos, payment gateways, and order management plans. Comment SHOP to know more.',
 cap_mg='3 kaaryam: online site aarambhikkunnathinu munpu product photokal, payment gateway, delivery nirvahanam enniva plan cheyyuka. Kooduthal ariyan SHOP ennu comment cheyyoo.')

