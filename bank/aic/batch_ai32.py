# aic: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd147', 'agency', 'A', 'office', 'എഐ എഴുതുന്ന വിവരങ്ങൾ \nഎല്ലാം ശരിയാണോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ആവശ്യങ്ങൾക്ക് എഐ എഴുതുന്ന കാര്യങ്ങൾ വിശ്വസിക്കാമോ?'), ('V', 'V', 'നേഹേ, എഐ ഒരു സഹായി മാത്രമാണ്, വിവരങ്ങൾ എല്ലാം ശരിയാകണം എന്നില്ല.'), ('A', 'A', 'അപ്പൊ നമ്മൾ ഓരോന്നും ഇരുന്ന് നോക്കണോ?'), ('V', 'wide', 'അതെ, പ്രത്യേകിച്ചും സ്ഥലപ്പേരുകളും ഫോൺ നമ്പറുകളും മറ്റും.'), ('V', 'V', 'എഐ ഡാറ്റ തരും, പക്ഷെ അതിന്റെ കൃത്യത ഉറപ്പാക്കേണ്ടത് നമ്മളാണ്.'), ('A', 'wide', 'ശരിയാണ്, അന്ധമായി വിശ്വസിക്കുന്നത് അപകടമാണല്ലേ.')],
 'വിവരങ്ങൾ എപ്പോഴും \nപരിശോധിക്കുക', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ നൽകുന്ന വിവരങ്ങൾ ബിസിനസ്സിൽ ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കുക. കൃത്യത ഉറപ്പാക്കാൻ ഒരു ഹ്യൂമൻ ചെക്ക് അത്യാവശ്യമാണ്. നിങ്ങളുടെ അഭിപ്രായം താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Be careful while using AI-generated data for your business. Human verification is a must for accuracy. Share your thoughts below.',
 cap_mg='AI nalkunna vivarangal business-il upayogikkumbol sradhikkyuka. Accuracy urappakkan human check venam. Ningalude abhiprayam parayoo.')

duo('acd148', 'coach', 'B', 'classroom', 'കണ്ടന്റ് ഐഡിയ കിട്ടാൻ \nബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'ആദർശേ, ഓരോ ദിവസവും പുതിയ പോസ്റ്റ് ഐഡിയകൾ കണ്ടെത്താൻ വലിയ പാടാണ്.'), ('V', 'V', 'നിമ്മീ, എഐ ടൂളുകൾ ഉപയോഗിച്ച് ഒരു മാസത്തെ ഐഡിയകൾ വേഗത്തിൽ കണ്ടെത്താം.'), ('A', 'A', 'അത് നമ്മുടെ ബിസിനസ്സിന് അനുയോജ്യമാകുമോ?'), ('V', 'wide', 'നമ്മുടെ സർവീസിനെ കുറിച്ച് പറഞ്ഞാൽ എഐ ടോപ്പിക്കുകൾ നൽകും.'), ('V', 'V', 'അതിൽ നിന്ന് നമുക്ക് ഇഷ്ടപ്പെട്ടവ മാത്രം തിരഞ്ഞെടുക്കാം.'), ('A', 'wide', 'ഇത് സമയം ഒരുപാട് ലാഭിക്കുമല്ലോ, ഇനി പ്ലാനിംഗ് എളുപ്പമാകും.')],
 'ഐഡിയകൾക്ക് ഇനി \nഎഐ', topics.CTAS['aic'][0], theme='new',
 cap_ml='കണ്ടന്റ് ഐഡിയകൾ കണ്ടെത്താൻ ബുദ്ധിമുട്ടുന്ന ബിസിനസ്സ് ഉടമകൾക്ക് എഐ ഒരു വലിയ സഹായമാണ്. കുറഞ്ഞ സമയത്തിനുള്ളിൽ കൂടുതൽ ടോപ്പിക്കുകൾ കണ്ടെത്താം. നിങ്ങൾക്ക് പുതിയ ഐഡിയകൾ വേണോ?',
 cap_en='AI is a great help for business owners struggling to find content ideas. Generate multiple topics in minutes. Need new ideas for your page?',
 cap_mg='Content ideas kandethan budhimuttunnavarkku AI oru valiya sahayamanu. Kuranya samayam kondu kooduthal topics kandetham. Ningalkku puthiya ideas venamo?')

duo('acd149', 'shop_owner', 'B', 'teashop', 'ഷോപ്പ് തുടങ്ങുന്നവർക്ക് \nഈ എഐ ടിപ്പ്', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ ഷോപ്പ് തുടങ്ങുകയാണ്, കണ്ടന്റ് ചെയ്യാൻ ആരുമില്ല.'), ('V', 'V', 'അനൂ, എങ്കിൽ എഐ സിസ്റ്റം ഉപയോഗിച്ച് കണ്ടന്റ് പ്ലാൻ ചെയ്തോളൂ.'), ('A', 'A', 'അതിന് വലിയ സാങ്കേതിക അറിവ് വേണോ?'), ('V', 'wide', 'വേണ്ട, ലളിതമായ നിർദ്ദേശങ്ങൾ നൽകിയാൽ എഐ സ്ക്രിപ്റ്റുകൾ നൽകും.'), ('V', 'V', 'ഇത് പുതിയ ബിസിനസ്സുകാർക്ക് ഒരു വലിയ ആശ്വാസമായിരിക്കും.'), ('A', 'wide', 'ഇതറിയാതെ ഞാൻ വിഷമിക്കുകയായിരുന്നു, ഉടനെ തുടങ്ങാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന \nകൂട്ടുകാരന്', topics.CTAS['aic'][0], theme='faq',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് എഐ ടൂളുകൾ എങ്ങനെ പ്രയോജനപ്പെടും എന്ന് നോക്കാം. കണ്ടന്റ് ക്രിയേഷൻ ഇനി എളുപ്പമാക്കാം. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How AI tools can help new business owners with content creation. Make your startup journey easier. Send this video to a friend starting a business.',
 cap_mg='Puthiya business thudangunnavarkku AI tools engane sahayikkum ennu nokkam. Content creation inee eluppamakkaam. Ee video ningalude koottukaranu ayachu kodukkyuka.')

