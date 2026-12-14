# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd060', 'shop_owner', 'A', 'teashop', 'AI graphs undakkan enthu sradhikkanam?', [('A', 'wide', 'വിഷ്ണൂ, ഡിസൈനുകൾക്കായി എഐ ടൂളുകൾ ഉപയോഗിക്കാറുണ്ടോ?'), ('V', 'V', 'അനൂ, ഇവ ഉപയോഗിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'ബ്രാൻഡിന്റെ ശൈലിക്ക് ചേരുന്നതാണോ എന്ന് നോക്കണം.'), ('V', 'wide', 'ആവശ്യമുള്ള മാറ്റങ്ങൾ വരുത്തി ഉപയോഗിക്കുക.')],
 'ബ്രാൻഡ് ലുക്ക് നിലനിർത്താൻ\nശ്രദ്ധയോടെ ചെയ്യുക.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ വഴി ഡിസൈനുകൾ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ബിസിനസ് പേജിന് ഇത് എത്രത്തോളം പ്രയോജനപ്പെടും? നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='What should be kept in mind when creating designs through AI? How useful is this for a business page? Tell your opinion.',
 cap_mg='AI vazhi designukal undakkumbol entokke sradhikkanam? Business paginu ithu ethratholam prayojanappedum? Ningalude abhiprayam parayoo.')

duo('acd061', 'busy_owner', 'B', 'canteen', 'AI schedule cheyyan enthu cheyyanam?', [('A', 'wide', 'അമലേ, പോസ്റ്റുകൾ മുൻകൂട്ടി ഷെഡ്യൂൾ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ആതിരേ, ഇതിനായി എന്ത് സിസ്റ്റമാണ് വേണ്ടത്?'), ('A', 'A', 'ശരിയായ ടൂളുകൾ വഴി സമയം ക്രമീകരിക്കാം.'), ('V', 'wide', 'ഓട്ടോമേഷൻ വഴി ജോലികൾ എളുപ്പമാക്കാം.')],
 'കൃത്യമായ പ്ലാനിങ് വഴി\nവലിയ മാറ്റം ഉണ്ടാക്കാം.', topics.CTAS['aic'][0], theme='new',
 cap_ml='പോസ്റ്റുകൾ മുൻകൂട്ടി ഷെഡ്യൂൾ ചെയ്യാൻ ഏത് സിസ്റ്റം ഉപയോഗിക്കാം? ബിസിനസ് കാര്യങ്ങൾ എളുപ്പമാക്കാൻ ഇത് അറിയൂ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Which system can be used to schedule posts in advance? Know this to make business work easier. Spread this info to others.',
 cap_mg='Postukal munkooti schedule cheyyan ethu system upayogikkam? Business karyangal eluppamakan ithu ariyoo. Ee vivaram mattullavarilekku ethiccoo.')

