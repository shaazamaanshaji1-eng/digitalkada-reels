# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd138', 'restaurant', 'A', 'shop', 'മെനു പ്രിന്റ് ചെയ്ത് മടുത്തോ?', [('A', 'wide', 'സുരേഷേ, റെസ്റ്റോറന്റിൽ മെനു കാർഡ് വീണ്ടും പ്രിന്റ് ചെയ്ത് പണം പോകുന്നു.'), ('V', 'V', 'ബിനൂ, മേശപ്പുറത്ത് ക്യൂആർ കോഡ് വെച്ചാൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.'), ('A', 'A', 'അപ്പോൾ വിഭവങ്ങളുടെ തുക മാറ്റാൻ പ്രിന്റ് ചെയ്യേണ്ടേ?'), ('V', 'wide', 'ഇല്ല, ഡിജിറ്റൽ സിസ്റ്റത്തിൽ വിവരങ്ങൾ എപ്പോൾ വേണമെങ്കിലും മാറ്റാം.'), ('V', 'V', 'പുതിയ വിഭവങ്ങൾ ചേർക്കാനും പഴയത് മാറ്റാനും എളുപ്പമാണ്.'), ('A', 'wide', 'എന്നാൽ ഉടൻ ഡിജിറ്റൽ മെനുവിലേക്ക് മാറ്റാം.')],
 'ഡിജിറ്റൽ മെനു സെറ്റാക്കൂ\nപ്രിന്റിംഗ് ചിലവ് ഒഴിവാക്കൂ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='റെസ്റ്റോറന്റുകളിൽ വിഭവങ്ങളുടെ വിവരം എളുപ്പത്തിൽ മാറ്റാൻ ക്യൂആർ മെനു സഹായിക്കും. പ്രിന്റിംഗ് ചെലവുകൾ ഒഴിവാക്കാൻ ഇത് നല്ലതാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഡിജിറ്റൽ സംവിധാനം കൊണ്ടുവരാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='QR menus help restaurants update item lists anytime without reprinting. It saves unnecessary management effort. Are you planning to switch to a digital QR menu?',
 cap_mg='Restaurant-il menu reprint cheyyathe QR code vazhi items update cheyyam. Nimbalude shop-il ee facility veno?')

duo('qrd142', 'restaurant', 'B', 'office', 'പുതിയ കട തുടങ്ങുന്ന അനിയന് അയക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ റെസ്റ്റോറന്റ് തുടങ്ങുമ്പോൾ ക്യൂആർ മെനു വേണോ?'), ('V', 'V', 'നേഹേ, തുടക്കത്തിലേ ഡിജിറ്റൽ സിസ്റ്റം വെച്ചാൽ പ്രിന്റിംഗ് ഒഴിവാക്കാം.'), ('A', 'A', 'ഇത് ചെയ്യാൻ എന്തൊക്കെ കാര്യങ്ങളാണ് അറിയേണ്ടത്?'), ('V', 'wide', 'ഹോസ്റ്റിംഗും പേജുകളുടെ എണ്ണവുമാണ് പ്രധാന ഘടകങ്ങൾ.'), ('V', 'V', 'ആവശ്യത്തിന് അനുസരിച്ച് സിസ്റ്റം മാറ്റിയെടുക്കാം.'), ('A', 'wide', 'പുതിയ ബിസിനസ്സ് തുടങ്ങുന്നവർക്ക് ഇത് നല്ല അറിവാണ്.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['qr'][0], theme='faq',
 cap_ml='പുതിയ റെസ്റ്റോറന്റുകളിലും കടകളിലും തുടക്കത്തിൽ തന്നെ ക്യൂആർ സിസ്റ്റം വെക്കുന്നത് പ്രിന്റിംഗ് കാര്യങ്ങൾ എളുപ്പമാക്കും. സ്ഥാപനത്തിന്റെ ആവശ്യങ്ങൾ അനുസരിച്ച് ഇത് പ്ലാൻ ചെയ്യാം. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Setting up a QR menu when starting a new business saves time and long-term reprinting effort. Plans vary based on screens and hosting. Send this to a friend starting a new business.',
 cap_mg='Puthiya shop thudangunna samayathu thante QR menu set cheyyുന്നത് nallathaannu. Puthiya shop thudangunna suhruthinu ayachu kodukkoo.')
