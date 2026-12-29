# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd238', 'small_shop', 'B', 'gulfoffice', 'ഗൾഫിൽ ബിസിനസ് ഉള്ളവർക്ക്\nപിഡബ്ല്യുഎ ഗുണകരമാണോ?', [('A', 'wide', 'ആസിഫേ, ദുബായിൽ ഒരു ചെറിയ ഷോപ്പ് നടത്തുകയാണ്, അവിടെ വെബ്സൈറ്റ് മതിയോ അതോ ആപ്പ് വേണോ?'), ('V', 'V', 'ഷഹാനേ, കുറഞ്ഞ ചിലവിൽ കൂടുതൽ ആളുകളിലേക്ക് എത്താൻ അവിടെയും പിഡബ്ല്യുഎ തന്നെയാണ് ലാഭകരം.'), ('A', 'A', 'അവിടെയുള്ളവർക്ക് ഇത് പെട്ടെന്ന് ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഒരു ലിങ്ക് അയച്ചു കൊടുത്താൽ അവർക്ക് അത് ഉടൻ തന്നെ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'V', 'അപ്ഡേഷൻ വരുമ്പോൾ അവർ വീണ്ടും ഡൗൺലോഡ് ചെയ്യേണ്ട ആവശ്യവുമില്ല.'), ('A', 'wide', 'ഗൾഫിലെ സുഹൃത്തുക്കൾക്കും ഈ വിവരം പറഞ്ഞു കൊടുക്കണം.')],
 'ഗൾഫിലെ ബിസിനസുകാർക്ക്\nഇതൊരു മികച്ച വഴി', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഗൾഫ് രാജ്യങ്ങളിൽ ബിസിനസ് ചെയ്യുന്ന മലയാളികൾക്ക് പിഡബ്ല്യുഎ ഒരു വലിയ അനുഗ്രഹമാണ്. കുറഞ്ഞ ചിലവിൽ മികച്ച ഡിജിറ്റൽ സാന്നിധ്യം ഉറപ്പാക്കാൻ ഇതിലൂടെ സാധിക്കും. നിങ്ങളുടെ പ്രവാസി സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Is PWA beneficial for business owners in the Gulf? It's a cost-effective way to build a digital presence. Share this with your friends running shops in Dubai or Qatar.",
 cap_mg='Gulf-il business ullavarkku PWA gunakaramaano? Kuranja chilavil nalla oru digital identity undaakkaan ithu sahayikkum. Ee video ningalude pravasi suhruthukkalkku ayachu kodukkuka.')
