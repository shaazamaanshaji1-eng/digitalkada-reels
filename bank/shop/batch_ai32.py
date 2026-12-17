# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd141', 'home_baker', 'A', 'home', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് എന്ത് വേണം?', [('A', 'wide', 'അരുണേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, ഓൺലൈൻ പണം വാങ്ങാൻ ഇത് ആവശ്യമാണ്.'), ('A', 'A', 'ഇതിന് എന്തെങ്കിലും പ്രത്യേകതകൾ ഉണ്ടോ?'), ('V', 'wide', 'ഓരോ ഇടപാടிற்கும் ചെറിയ ഫീസ് വരാം.'), ('V', 'V', 'തുടങ്ങാൻ കെ.വൈ.സി. പരിശോധനകളും വേണം.'), ('A', 'wide', 'ഇത് കൃത്യമായി മനസ്സിലാക്കി തുടങ്ങാം.')],
 'പണം സ്വീകരിക്കാൻ\nപേയ്മെന്റ് ഗേറ്റ്\u200cവേ അറിയൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പുകളിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്? അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='How payment gateways work for online stores. Important details like transaction fees and verification checks.',
 cap_mg='Payment gateway eppadi work cheyyum? Transaction feeyum KYC-yum kurichu ariyan ithu kaanu.')

duo('spd144', 'nri_seller', 'B', 'gulfoffice', 'ഓർഡറുകൾ ദിവസവും ആര് നോക്കും?', [('A', 'wide', 'ആസിഫേ, ഓർഡറുകൾ ദിവസവും ആര് നോക്കും?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ ഷോപ്പിൽ ഡെയിലി സ്റ്റോക്ക് നോക്കണം.'), ('A', 'A', 'അത് എങ്ങനെ മാനേജ് ചെയ്യും?'), ('V', 'wide', 'ഓർഡറുകൾ കൃത്യമായി ട്രാക്ക് ചെയ്യാൻ ആളുകൾ വേണം.'), ('V', 'V', 'ഇത് ഓരോ പ്രൊജക്റ്റിനും മാറും.'), ('A', 'wide', 'ഇത് മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.')],
 'സ്റ്റോക്ക് മാനേജ്മെന്റ്\nവളരെ പ്രധാനമാണ്', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെയിലി ഓർഡറുകളും സ്റ്റോക്കും എങ്ങനെ മാനേജ് ചെയ്യാം? അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Managing daily orders and stock for your online store. Who takes care of it every day?',
 cap_mg='Daily orders and stock engane manage cheyyum? Project anusarichu ithu maarum.')

duo('spd145', 'home_baker', 'A', 'classroom', 'ഓൺലൈൻ ഷോപ്പിന് റിട്ടേൺ പോളിസി', [('A', 'wide', 'ആദർശേ, റിട്ടേൺ പോളിസി എന്തിനാണ്?'), ('V', 'V', 'നിമ്മീ, കസ്റ്റമർക്ക് സംശയങ്ങൾ ഒഴിവാക്കാൻ ഇത് വേണം.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് ബാധകമാകുന്നത്?'), ('V', 'wide', 'ഓരോ ഉൽപ്പന്നത്തിനും ഇത് വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'വ്യക്തമായ പോളിസി വിശ്വാസ്യത കൂട്ടും.'), ('A', 'wide', 'ഇത് വെബ്സൈറ്റിൽ ചേർക്കണം.')],
 'റിട്ടേൺ പോളിസി\nബിസിനസിന് അത്യാവശ്യം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പുകളിൽ റിട്ടേൺ പോളിസി എന്തിന് വേണം? ഇത് ബിസിനസിനെ എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ.',
 cap_en='Why return policies matter for online shops. Send this to a friend who is starting a new shop.',
 cap_mg='Return policy enthu kondu venam? Puthiya shop thudangunna kuttukaariku ithu ayachu kodukku.')

