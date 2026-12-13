# uiux: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd033', 'startup_founder', 'A', 'cafe', 'ഉപയോഗിക്കാൻ എളുപ്പമാണോ എന്ന് നോക്കൂ', [('A', 'wide', 'റോഷാ, ഡിസൈൻ നല്ലാണെങ്കിൽ ഉപയോക്താക്കൾ ചെയ്യും എന്നു കരുതരുത്'), ('V', 'V', 'ആൽവിനേ, എന്നാൽ എങ്ങനെ പരിശോധിക്കും?'), ('A', 'A', 'ക്ലിക്ക് ചെയ്ത് ഫലം കിട്ടുന്ന പ്രോട്ടോടൈപ്പ് സഹായിക്കും'), ('V', 'wide', 'മുൻപ് പരീക്ഷിക്കൂ, പിന്നെ നിർമ്മിക്കൂ')],
 'പരീക്ഷണത്തെ മൂല്യവിലയിരുത്തരുത്\nപിന്നെ നിർമ്മിക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഉപയോഗിക്കാൻ എളുപ്പമാണോ എന്ന് നോക്കൂ. ക്ലിക്ക് ചെയ്ത് ഫലം കിട്ടുന്ന പ്രോട്ടോടൈപ്പ് സഹായിക്കും. സുഹൃത്ത് ആപ്പ് തുടങ്ങുമ്പോൾ ഇത് അയക്കൂ.',
 cap_en='Check if it is easy to use. Clickable prototypes help a lot. Send this to a friend starting an app.',
 cap_mg='Use cheyyaan eluppamaano ennodu nokku. Click cheythu phalam kittunna prototype sahayikkum. Friend app thudangunpil ithu ayanku.')

duo('uxd034', 'website_owner', 'A', 'office', 'ചെറിയ ഫോണിൽ വെബ്സൈറ്റ് വ്യക്തമാണോ?', [('A', 'wide', 'രാഹുലേ, ലാപ്ടോപ്പിൽ നല്ലാണെങ്കിലും ഫോണിൽ പ്രശ്നമുണ്ടാകാം'), ('V', 'V', 'നേഹേ, ഈ പ്രശ്നം എങ്ങനെ പരിഹരിക്കും?'), ('A', 'A', 'ചെറിയ സ്ക്രീനിലും വായിക്കാവുന്ന ടെക്സ്റ്റ് വേണം'), ('V', 'wide', 'ഫോൺ ഉപയോക്താവിനെ മറക്കരുത്')],
 'ഫോൺ ഉപയോക്താവിനെ മറക്കരുത്\nവെബ്സൈറ്റ് വ്യക്തമാക്കാം', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ചെറിയ ഫോണിൽ വെബ്സൈറ്റ് വ്യക്തമാണോ? ലാപ്ടോപ്പിൽ നല്ലാണെങ്കിലും ഫോണിൽ പ്രശ്നമുണ്ടാകാം. നിങ്ങളുടെ വെബ്സൈറ്റ് ഫോണിൽ നോക്കിയിട്ടുണ്ടോ?',
 cap_en='Is your website clear on small phones? It may look good on laptop but fail on mobile. Have you checked your site on a phone?',
 cap_mg='Cheriy phone-il website vyakthamana? Laptop-il nallaaneenkilum phone-il prashnmundakam. Ningalude website phone-il nokkiyittundo?')

duo('uxd038', 'website_owner', 'A', 'teashop', 'സുഹൃത്ത് ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ഡിസൈൻ മാത്രം നോക്കി തീരുമാനിക്കരുത്'), ('V', 'V', 'അനൂ, എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ഉപയോക്താവിന്റെ യാത്ര എളുപ്പമാക്കണം'), ('V', 'wide', 'ഈ വീഡിയോ സുഹൃത്തിന് അയക്കൂ')],
 'ഈ വീഡിയോ സുഹൃത്തിന് അയക്കൂ\nഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='സുഹൃത്ത് ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ. ഡിസൈൻ മാത്രം നോക്കി തീരുമാനിക്കരുത്. നിങ്ങളുടെ സുഹൃത്ത് ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ ഇത് അയക്കൂ.',
 cap_en='When a friend starts an online shop. Do not decide based on design alone. Send this to your friend when they start an online shop.',
 cap_mg='Friend online shop thudangunpil. Design maatram nokku theerumanikkaru. Ningalude friend online shop thudangunpil ithu ayanku.')
