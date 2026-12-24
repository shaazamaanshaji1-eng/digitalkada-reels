# uiux: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd220', 'startup_founder', 'A', 'teashop', 'പുതിയ ഷോപ്പ് തുടങ്ങുന്നവർ\nഈ ഡിസൈൻ അറിവ് അറിയണം', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുകയാണ്, ഡിസൈൻ എങ്ങനെ വേണം?'), ('V', 'V', 'അനൂ, ആളുകൾക്ക് സാധനങ്ങൾ എളുപ്പത്തിൽ കണ്ട് ഓർഡർ ചെയ്യാൻ പറ്റുന്ന രീതിയിലാകണം.'), ('A', 'A', 'അതിന് എന്താണ് ആദ്യം ചെയ്യേണ്ടത്?'), ('V', 'wide', 'നിങ്ങളുടെ ബ്രാൻഡിന് ചേരുന്ന ലേഔട്ടും വ്യക്തമായ ഫോട്ടോകളും ഉപയോഗിക്കണം.'), ('V', 'V', 'മൊബൈലിൽ ഉപയോഗിക്കുന്നവർക്കാണ് മുൻഗണന നൽകേണ്ടത്.'), ('A', 'wide', 'ഇത് ഷോപ്പ് തുടങ്ങുന്ന എന്റെ സുഹൃത്തിനും ഉപകാരപ്പെടും.')],
 'ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='പുതിയ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്നവർക്കായി ചില ഡിസൈൻ ടിപ്സ്. മൊബൈൽ യൂസേഴ്സിന് മുൻഗണന നൽകി വേണം ഡിസൈൻ ചെയ്യാൻ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Design tips for those starting a new online shop. Prioritize mobile users in your design. Send this to a friend starting a new business.',
 cap_mg='Puthiya online shop thudangunnavarkkayi chila design tips. Mobile usersinu munganana nalki venam design cheyyaan. Puthiya business thudangunna suhruthinu ithu ayachu kodukkoo.')

