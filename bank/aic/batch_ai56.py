# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd260', 'shop_owner', 'B', 'cafe', 'ഷോപ്പ് പോസ്റ്റുകൾ AI വഴി തനിയെ വരുമോ?', [('A', 'wide', 'റോഷാ, എന്റെ കടയിലെ പോസ്റ്റുകൾ എഐ വഴി തനിയെ ഓട്ടോമേറ്റ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, പറ്റും, പോസ്റ്റ് ആശയങ്ങളും ക്യാപ്ഷനും ഗ്രാഫിക്സും തനിയെ വരും.'), ('A', 'A', 'അപ്പോൾ പോസ്റ്റ് ചെയ്യുന്നതും തനിയെ നടക്കുമോ?'), ('V', 'wide', 'അതെ, എല്ലാം ഷെഡ്യൂൾ ചെയ്ത് സെറ്റ് ചെയ്യുന്ന ഓട്ടോമേഷൻ സിസ്റ്റം ഉണ്ട്.'), ('V', 'V', 'പക്ഷേ ക്വാളിറ്റിയും വിവരങ്ങളും ശരിയാണെന്ന് നമ്മൾ ഉറപ്പ് വരുത്തണം.'), ('A', 'wide', 'സൂപ്പർ, എന്നാൽ എന്റെ ഷോപ്പിനും ഈ സിസ്റ്റം ഉടൻ ചെയ്യണം.')],
 'പോസ്റ്റുകൾ തനിയെ വരും\nസിസ്റ്റം ശരിയായി സെറ്റ് ചെയ്യൂ', topics.CTAS['aic'][0], theme='crm',
 cap_ml='കടകളുടെ സോഷ്യൽ മീഡിയ പോസ്റ്റുകൾ ഓട്ടോമേറ്റ് ചെയ്യുന്ന രീതി അറിയൂ. ദിവസവും സമയവും അധ്വാനവും ലാഭിക്കാൻ ഇത് സഹായിക്കും. ഈ സിസ്റ്റം നിങ്ങളുടെ ബിസിനസിൽ വേണമെന്നുണ്ടോ?',
 cap_en='Discover how shop owners automate their social media graphics and content posting. Save time daily using simple setups. Interested in building a workflow for your business?',
 cap_mg='Kadakalude social media postuukal automate cheyyunna reethi ariyoo. Samayam labhikkan ithu sahayikkum. Ee system ningalude businessil venamo?')
