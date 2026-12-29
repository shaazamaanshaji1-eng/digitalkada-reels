# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd248', 'startup_founder', 'A', 'cafe', 'നല്ല ഡിസൈൻ എന്നത് ഭംഗി മാത്രമാണോ?', [('A', 'wide', 'റോഷാ, നല്ല കളറുകൾ കൊടുത്താൽ ഡിസൈൻ മികച്ചതാകുമോ?'), ('V', 'V', 'ആൽവിനേ, നിറങ്ങൾ മാത്രം പോരാ, വായനാസുഖമുള്ള അക്ഷരങ്ങളും വേണം.'), ('A', 'A', 'ചെറിയ ഫോണുകളിൽ നോക്കുമ്പോൾ പ്രശ്നം വരുമോ?'), ('V', 'wide', 'വരും, ചെറിയ സ്ക്രീനിലും ലേഔട്ട് കൃത്യമായിരിക്കണം.'), ('V', 'V', 'എങ്കിലേ ആളുകൾക്ക് തടസ്സമില്ലാതെ ഉപയോഗിക്കാൻ കഴിയൂ.'), ('A', 'wide', 'ഡിസൈൻ ചെയ്യുമ്പോൾ ഇത് ആദ്യം തന്നെ നോക്കണം.')],
 'ഡിസൈൻ നിറം മാത്രമല്ല\nഉപയോഗവും പ്രധാനമാണ്', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='ഓൺലൈൻ കടകൾക്കും വെബ്സൈറ്റുകൾക്കും ഡിസൈൻ വലിയ പങ്കുവഹിക്കുന്നു. ചെറിയ സ്ക്രീനുകളിൽ വായിക്കാൻ കഴിയുന്ന രീതിയിൽ ലേഔട്ട് മാറ്റുക. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Good design goes beyond pleasing colors on your website. Readable text and consistent layout are essential. Got any questions for us?',
 cap_mg='Nalla design ennaal nalla colors maathramalla. Vayana sukhavum layout-um pradhanamaanu. Ningalkku enthenkilum samshayam undo?')
