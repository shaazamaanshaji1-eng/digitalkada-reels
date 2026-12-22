# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd147', 'supermarket', 'B', 'teashop', 'ക്യൂആർ മെനു ചെയ്യാൻ\nഎന്താണ് ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'വിഷ്ണൂ, സൂപ്പർമാർക്കറ്റിൽ ഓഫറുകൾ കാണിക്കാൻ ഒരു ക്യൂആർ കോഡ് വേണം, എന്താണ് വഴി?'), ('V', 'V', 'അനൂ, ആദ്യം നിങ്ങളുടെ ഐറ്റംസിന്റെ എണ്ണവും ഫീച്ചേഴ്സും നോക്കി പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'എല്ലാ ക്യൂആർ മെനുവിനും ഒരേ ചിലവാണോ വരുന്നത്?'), ('V', 'wide', 'അല്ല, നിങ്ങൾക്ക് വേണ്ട സൗകര്യങ്ങൾ അനുസരിച്ചാണ് ഇതിന്റെ മാറ്റങ്ങൾ വരുന്നത്.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയെക്കുറിച്ച് ഡെവലപ്പറോടു ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, പ്ലാൻ ചെയ്തിട്ട് തന്നെ തുടങ്ങാം.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്ത്\nക്യൂആർ തുടങ്ങാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='സൂപ്പർമാർക്കറ്റിലോ മറ്റ് ബിസിനസുകളിലോ ക്യൂആർ മെനു തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ പലതുണ്ട്. ആവശ്യങ്ങൾക്കനുസരിച്ച് മാറ്റങ്ങൾ വരാം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='There are several things to consider when starting a QR menu for supermarkets or other businesses. Requirements vary by project. Have questions?',
 cap_mg='Supermarketilo matu businessukalilo QR menu thudangumpol shraddhikkenda karyangal palathundu. Aavashyangalkkanusarichu maattangal varaam. Samshayangal undo?')

duo('qrd149', 'restaurant', 'A', 'office', 'പുതിയ റെസ്റ്റോറന്റ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ റെസ്റ്റോറന്റ് തുടങ്ങുകയാണ്, മെനു കാർഡിന്റെ കാര്യത്തിൽ ഒരു സംശയം.'), ('V', 'V', 'നേഹേ, ഇപ്പോൾ ട്രെൻഡ് ക്യൂആർ മെനുവാണ്, അത് പരീക്ഷിച്ചു നോക്കൂ.'), ('A', 'A', 'ഇത് ഉണ്ടാക്കാൻ വലിയ ടെക്നിക്കൽ അറിവ് വേണോ?'), ('V', 'wide', 'ഇല്ല, ഒരു വെബ് ലിങ്ക് ക്യൂആർ കോഡിലേക്ക് കണക്ട് ചെയ്താൽ മതി.'), ('V', 'V', 'പിന്നീട് എപ്പോൾ വേണമെങ്കിലും നിങ്ങൾക്ക് തന്നെ ഐറ്റംസ് മാറ്റാൻ പറ്റും.'), ('A', 'wide', 'ഇതൊരു ഉപകാരമുള്ള അറിവാണല്ലോ, അവനോട് പറയാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ സുഹൃത്ത് പുതിയൊരു റെസ്റ്റോറന്റ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? മെനു കാർഡിന് പകരം ക്യൂആർ മെനു ഉപയോഗിക്കുന്നതിനെക്കുറിച്ച് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Is your friend planning to start a new restaurant? Send them this video about using QR menus instead of traditional menu cards.',
 cap_mg='Ningalude suhruthu puthiyoru restaurant thudangaan plan cheyyunnundo? Menu cardinu pakaram QR menu upayogikkunnathinekurichu ee video ayachu kodukkoo.')

