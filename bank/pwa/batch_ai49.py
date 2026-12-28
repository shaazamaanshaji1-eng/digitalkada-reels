# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd202', 'small_shop', 'A', 'gulfoffice', 'ഗൾഫിൽ ബിസിനസ്സ് \nചെയ്യുന്നവർക്ക് ഇത് വേണോ?', [('A', 'wide', 'ആസിഫേ, ദുബായിലെ ഷോപ്പിന് ആപ്പ് വേണമെന്ന് ആഗ്രഹമുണ്ട്, പക്ഷെ പ്ലാനിംഗ് അറിയില്ല.'), ('V', 'V', 'ഷഹാനേ, ആദ്യം നിങ്ങളുടെ ആവശ്യങ്ങൾ ലിസ്റ്റ് ചെയ്യൂ, അത് അനുസരിച്ചാണ് ചെലവ് വരുന്നത്.'), ('A', 'A', 'ഡെവലപ്പർ ചോദിക്കുന്ന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'എത്ര പേജുകൾ വേണം, എന്തൊക്കെ ഫീച്ചറുകൾ വേണം എന്നതൊക്കെ പ്രധാനമാണ്.'), ('V', 'V', 'പിഡബ്ല്യുഎ ആണെങ്കിൽ ചെലവ് കുറഞ്ഞ രീതിയിൽ തുടങ്ങാൻ സാധിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ഇത് നാട്ടിൽ ബിസിനസ്സ് തുടങ്ങുന്ന അനിയന് അയച്ചു കൊടുക്കാം.')],
 'നാട്ടിൽ ബിസിനസ്സ് \nതുടങ്ങുന്ന അനിയന്', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഗൾഫിലും നാട്ടിലും ബിസിനസ്സ് ചെയ്യുന്നവർക്ക് ഒരുപോലെ ഉപകാരപ്പെടുന്ന വിവരങ്ങൾ. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Useful information for business owners in Gulf and Kerala. Send this to your friend.',
 cap_mg='Gulf-ilum nattilum business cheyyunnavarkku upakarappedunna vivarangal. Ee video ningalude koottukaranu ayachu kodukkuka.')

