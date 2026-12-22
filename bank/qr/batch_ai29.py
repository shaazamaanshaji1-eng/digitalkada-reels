# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd143', 'restaurant', 'B', 'office', 'മെനു കാർഡ് വീണ്ടും\nപ്രിന്റ് ചെയ്യാതെ മാറ്റാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ഹോട്ടലിൽ ഐറ്റംസ് മാറുമ്പോൾ മെനു കാർഡ് വീണ്ടും പ്രിന്റ് ചെയ്യാൻ നല്ല ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, അതിന് ക്യൂആർ മെനു ഉപയോഗിച്ചാൽ മതി. കസ്റ്റമർ ഫോണിൽ തന്നെ ലിസ്റ്റ് കാണും.'), ('A', 'A', 'പക്ഷേ ഓരോ തവണ ഐറ്റംസ് കൂടുമ്പോഴും കോഡ് മാറ്റേണ്ടി വരില്ലേ?'), ('V', 'wide', 'ഒരിക്കലുമില്ല. ആ ഒരൊറ്റ ക്യൂആർ കോഡ് മതി. ഉള്ളിലെ ലിസ്റ്റ് നമുക്ക് എപ്പോൾ വേണമെങ്കിലും മാറ്റാം.'), ('V', 'V', 'ലിസ്റ്റിലെ പേജുകളുടെ എണ്ണവും ഫീച്ചറുകളും അനുസരിച്ചാണ് ഇത് സെറ്റ് ചെയ്യുന്നത്.'), ('A', 'wide', 'എങ്കിൽ പ്രിന്റിംഗ് ലാഭിക്കാൻ ഇത് തന്നെ നല്ല വഴിയാണല്ലോ.')],
 'പ്രിന്റിംഗ് ഒഴിവാക്കാം\nക്യൂആർ മെനുവിലൂടെ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ മെനു കാർഡ് ഇടയ്ക്കിടെ പ്രിന്റ് ചെയ്യുന്നത് ഒഴിവാക്കണോ? ക്യൂആർ മെനു ഉപയോഗിച്ച് എളുപ്പത്തിൽ ഐറ്റംസ് അപ്ഡേറ്റ് ചെയ്യാം. കൂടുതൽ വിവരങ്ങൾക്കായി മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Tired of reprinting menu cards for your restaurant? Use a QR menu to update items instantly on customers' phones. Want to know how?",
 cap_mg='Menu card veendum print cheyyenda. QR menu vazhi items eppol venamengilum update cheyyam. Engine ennu ariyo?')
