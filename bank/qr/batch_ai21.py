# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd112', 'restaurant', 'A', 'home', 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന \nഅനിയന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അരുണേ, അനിയൻ ഒരു പുതിയ കഫെ തുടങ്ങുകയാണ്, എന്ത് ടെക്നോളജി വേണം അവിടെ?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം തന്നെ ഒരു ക്യൂആർ മെനു സെറ്റ് ചെയ്യാൻ പറയൂ.'), ('A', 'A', 'അതുകൊണ്ട് പ്രത്യേകിച്ച് ഗുണം ഉണ്ടോ?'), ('V', 'wide', 'സ്റ്റാഫിന്റെ കുറവുണ്ടെങ്കിലും കസ്റ്റമർക്ക് വെയിറ്റ് ചെയ്യാതെ മെനു നോക്കാം.'), ('V', 'V', 'പുതിയ ഐറ്റംസ് വരുമ്പോൾ വേഗത്തിൽ ലിസ്റ്റിൽ ചേർക്കാനും സാധിക്കും.'), ('A', 'wide', 'ശരിയാണ്, പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് ഇത് നല്ലൊരു ഐഡിയ ആണ്.')],
 'പുതിയ സംരംഭകർക്ക്\nഈ അറിവ്', topics.CTAS['qr'][0], theme='crm',
 cap_ml='പുതിയ ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഈ വീഡിയോ ഉപകാരപ്പെടും. ക്യൂആർ മെനുവിന്റെ പ്രാധാന്യത്തെക്കുറിച്ച് അറിയാൻ ഇത് അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential tech for new shop owners. Send this to someone starting a business to help them set up a QR menu.',
 cap_mg='Puthiya shop thudanguna friendsinu ithu ayachu kodukkoo. QR menu businessil valare nallathaanu.')
