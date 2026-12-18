# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd135', 'app_owner', 'B', 'canteen', 'ആപ്പ് നിർമ്മാണത്തിൽ ഈ അബദ്ധം അരുത്?', [('A', 'wide', 'അമലേ, ആപ്പിൽ നിറങ്ങൾ മാത്രം മാറ്റിയാൽ ആൾക്കാർ ഉപയോഗിക്കുമോ?'), ('V', 'V', 'ആതിരേ, ഇല്ല, യുഎക്സ് ലളിതമല്ലെങ്കിൽ ആളുകൾ ആപ്പ് ഒഴിവാക്കും.'), ('A', 'A', 'എങ്ങനെയാണ് ആളുകൾ പെട്ടെന്ന് ആപ്പ് ഉപേക്ഷിക്കുന്നത്?'), ('V', 'wide', 'ബട്ടണുകൾ കാണാതെ വരികയും ചെയ്യേണ്ട കാര്യം നടക്കാതിരിക്കുകയും ചെയ്യുമ്പോൾ.'), ('V', 'V', 'ചെറിയ ഫോണുകളിൽ ഫോണ്ടുകൾ വായിക്കാൻ പറ്റിയില്ലെങ്കിലും ആൾക്കാർ പോകും.'), ('A', 'wide', 'പുതിയ ആപ്പ് തുടങ്ങുന്ന എന്റെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ ആപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചു നൽകൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='ആപ്പുകളിൽ ഭംഗിയുള്ള നിറങ്ങൾ മാത്രം പോരാ, ഉപയോഗിക്കാൻ എളുപ്പമുള്ള യുഎക്സ് കൂടി വേണം. ബട്ടണുകളും ടെക്സ്റ്റുകളും വ്യക്തമല്ലെങ്കിൽ ആളുകൾ ഉപേക്ഷിക്കും. പുതിയ ആപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Visual UI alone won't keep app users if UX is confusing. Clear steps and buttons prevent user drop-off. Send this to a friend building a new app.",
 cap_mg='App-ukalil bhangiyulla colour-ukal mathram pora, upayogikkan eluppamulla UX koodi venam. Button-kalum text-kalum vyakthamallengil aalukal upapekshikkum. Puthiya app thudangunna ningalude koottukaaranu ithu ayachu kodukkoo.')
