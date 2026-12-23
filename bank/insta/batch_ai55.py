# insta: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd226', 'shop_owner', 'B', 'teashop', 'പുതിയ കട തുടങ്ങുന്നവർ ഡിഎം വിടുന്നുവോ?', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ കടയുടെ ഇൻസ്റ്റഗ്രാം പേജിൽ മെസ്സേജ് വരുന്നുണ്ട്.'), ('V', 'V', 'അനൂ, മെറ്റാ എപിഐ വഴി മറുപടി അയക്കാൻ സംവിധാനം ഉണ്ട്.'), ('A', 'A', 'തേർഡ് പാർട്ടി ആപ്പുകൾ ഉപയോഗിച്ചാൽ അക്കൗണ്ട് പോകുമോ?'), ('V', 'wide', 'അനധികൃത ആപ്പുകൾ വഴി ഫോളോവേഴ്സിനെ കൂട്ടിയാൽ അക്കൗണ്ട് ബ്ലോക്കാകും.'), ('V', 'V', 'ഔദ്യോഗിക സംവിധാനം വഴി കമന്റുകൾക്ക് കൃത്യമായി ഡിഎം അയക്കാം.'), ('A', 'wide', 'എന്നാൽ ശരിയായ മെറ്റാ സെറ്റിംഗ്സ് തന്നെ ചെയ്യാം.')],
 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം വഴി ബിസിനസ് ചെയ്യുന്നവർ ഔദ്യോഗിക മെറ്റാ എപിഐ മാത്രം ഉപയോഗിക്കുക. വ്യാജ ആപ്പുകൾ അക്കൗണ്ട് ബ്ലോക്ക് ആകാൻ കാരണമാകും. കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Instagram business accounts should use official Meta APIs for automation. Unofficial apps risk getting your account banned. Send this to a friend starting a shop.',
 cap_mg='Instagram vazhi business cheyyunnavar official Meta API mathram upayogikkuka. Fake apps account block aakan kaaranamaakum. Kada thudangunna ningalude suhruthinnu ithu ayachu kodukkoo.')
