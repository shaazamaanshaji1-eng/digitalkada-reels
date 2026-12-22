# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd118', 'real_estate', 'B', 'office', 'സിആർഎം ചെയ്യാൻ\nഎത്ര പണം വേണം?', [('A', 'wide', 'രാഹുലേ, റിയൽ എസ്റ്റേറ്റ് ബിസിനസിന് ഒരു സിആർഎം വേണം, ഇതിന്റെ ചിലവ് എങ്ങനെയാണ് വരുന്നത്?'), ('V', 'V', 'നേഹേ, അത് ഓരോ പ്രോജക്ടിന്റെയും ഫീച്ചേഴ്സ് അനുസരിച്ച് മാറും.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് ഇതിനെ ബാധിക്കുന്നത്?'), ('V', 'wide', 'എത്ര പേർക്ക് ലോഗിൻ വേണം, എന്തൊക്കെ റിപ്പോർട്ടുകൾ വേണം എന്നതൊക്കെ നോക്കണം.'), ('V', 'V', 'റെഡിമേഡ് സിസ്റ്റം വേണോ അതോ നമുക്ക് വേണ്ടി പ്രത്യേകം ഉണ്ടാക്കണോ എന്നതും പ്രധാനമാണ്.'), ('A', 'wide', 'മനസ്സിലായി, എന്റെ ആവശ്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്തിട്ട് വേണം തുടങ്ങാൻ.')],
 'ആവശ്യങ്ങൾ അറിഞ്ഞു\nതിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് ബിസിനസിന് സിആർഎം ഒരുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഫീച്ചേഴ്സും ലോഗിൻ എണ്ണവും അനുസരിച്ചാണ് ഇതിന്റെ നിർമ്മാണ രീതി മാറുന്നത്. നിങ്ങളുടെ ആവശ്യങ്ങൾ ആദ്യം പ്ലാൻ ചെയ്യൂ.',
 cap_en="Planning a CRM for your real estate business? The complexity and features determine how it's built. Always plan your requirements before starting the project.",
 cap_mg='Real estate businessinu CRM orukkumbol dhyanikkuka. Featuresum login countum anusarichaanu ithinte nirmana reethi maarunnathu. Ningalude aavashyangal aadyam plan cheyyoo.')
