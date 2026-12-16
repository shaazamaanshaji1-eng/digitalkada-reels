# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd060', 'restaurant', 'B', 'teashop', 'പ്ലേ സ്റ്റോറിൽ ഇടാതെ ആപ്പ് കിട്ടുമോ?', [('A', 'wide', 'വിഷ്ണൂ, റെസ്റ്റോറന്റ് മെനു കാണിക്കാൻ ആപ്പ് വേണം, പക്ഷെ പ്ലേ സ്റ്റോർ വഴി അല്ലാതെ പറ്റുമോ?'), ('V', 'V', 'അനൂ, പിഡബ്ല്യുഎ സാങ്കേതികവിദ്യ വഴി ബ്രൗസറിൽ നിന്ന് നേരിട്ട് ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ സ്റ്റോർ അപ്രൂവൽ ഒന്നും കാത്തുനിൽക്കേണ്ടേ?'), ('V', 'wide', 'ഒരു അപ്രൂവലും വേണ്ട, ലിങ്ക് അയച്ചു കൊടുത്താൽ കസ്റ്റമർക്ക് ഫോണിലേക്ക് മാറ്റാം.'), ('V', 'V', 'ഇന്റർനെറ്റ് കുറവുള്ളപ്പോഴും മെനു പേജുകൾ വേഗത്തിൽ കാണാൻ സാധിക്കും.'), ('A', 'wide', 'മെനു അപ്ഡേറ്റ് ചെയ്യാൻ കസ്റ്റമേഴ്സിനോട് ആപ്പ് അപ്ഡേറ്റ് ചെയ്യാൻ പറയണ്ടല്ലോ!')],
 'സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ\nപിഡബ്ല്യുഎ ഉപയോഗിക്കാം', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='റെസ്റ്റോറന്റുകൾക്കും ഷോപ്പുകൾക്കും പ്ലേ സ്റ്റോർ അപ്രൂവൽ ഇല്ലാതെ തന്നെ ആപ്പ് പോലെ ഉപയോഗിക്കാവുന്ന പിഡബ്ല്യുഎ സഹായിക്കും. പുതിയ രീതികളെക്കുറിച്ച് കൂടുതലറിയാൻ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en='Get an app-like experience for your restaurant menu without publishing on store apps using PWA. Follow for more tech tips.',
 cap_mg='Restaurant menu app pole kaanikkan Play Store approval venda. PWA kurichu kooduthal ariyaan page follow cheyyu.')
