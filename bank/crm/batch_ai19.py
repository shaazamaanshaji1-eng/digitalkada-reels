# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd087', 'trader', 'B', 'shop', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, എന്റെ സുഹൃത്ത് പുതിയൊരു കട തുടങ്ങാൻ പോകുകയാണ്.'), ('V', 'V', 'ബിനൂ, തുടക്കത്തിൽ തന്നെ കസ്റ്റമർ വിവരങ്ങൾ സിആർഎമ്മിൽ വെക്കാൻ പറയൂ.'), ('A', 'A', 'ആദ്യമേ സിആർഎം വേണമെന്നുണ്ടോ?'), ('V', 'wide', 'ആദ്യമേ വെച്ചാൽ പഴയ കസ്റ്റമർ വിവരങ്ങൾ സുരക്ഷിതമായി ഒരിടത്തുണ്ടാകും.'), ('V', 'V', 'പഴയ ആൾക്കാരെ വീണ്ടും ബന്ധപ്പെടാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഈ വിവരം ഞാൻ സുഹൃത്തിന് പറഞ്ഞു കൊടുക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ തന്നെ കസ്റ്റമർ വിവരങ്ങൾ സിആർഎമ്മിൽ മാറ്റുന്നത് ഭാവിയിലേക്ക് സഹായകരമാകും. പുതിയ കടയോ ബിസിനസോ തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Starting a new business? Set up a customer tracking CRM right from the beginning to save contacts safely. Send this video to a friend starting a new shop!',
 cap_mg='Puthiya business thudangunna suhrutho? Customer details adyam muthale CRM-il sookshikkaan parayoo. Puthiya shop thudangunna friend-nu ee video ayachu kodukkoo!')

