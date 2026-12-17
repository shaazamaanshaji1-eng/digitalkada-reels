# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt152', 'nri_seller', 'B', 'gulfoffice', 'ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ഇത് അയക്കൂ', [('A', 'wide', 'ആസിഫേ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാർക്ക് എന്ത് നൽകണം?'), ('V', 'V', 'ഷഹാനേ, അവർക്ക് ഈ വിവരം ഉടൻ അയച്ചു കൊടുക്കൂ.'), ('A', 'A', 'ഇതിൽ എന്തൊക്കെയാണ് പ്രധാനമായി പറയേണ്ടത്?'), ('V', 'wide', 'ഫോട്ടോ, പ്രൈസ്, പേയ്മെന്റ്, ഡെലിവറി പ്ലാൻ എന്നിവ വേണം.'), ('V', 'V', 'സ്വന്തം വെബ്സൈറ്റ് വഴിയുള്ള നേട്ടങ്ങളും പറഞ്ഞു കൊടുക്കാം.'), ('A', 'wide', 'ഞാൻ ഇത് എൻ്റെ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് ഉടൻ അയച്ചു കൊടുക്കൂ. ഫോട്ടോയും പേയ്മെന്റും ഡെലിവറിയും ഒക്കെ പ്രധാനമാണ്. ആർക്കാണ് ഇത് അയക്കേണ്ടത്?',
 cap_en='Send this immediately to your friend who wants to start an online shop. Photos, payments, and delivery are important. Who needs to see this?',
 cap_mg='Online shop thudangaan aagrahikkunna ningalude suhruthinu ithu udan ayachu kodukoo. Photo-um payment-um delivery-um okke pradhanam aanu. Aarkkaan ithu ayക്കേണ്ടathe?')

