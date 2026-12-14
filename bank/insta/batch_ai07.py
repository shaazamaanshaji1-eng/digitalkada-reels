# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd029', 'shop_owner', 'B', 'shop', 'കമന്റ് ചെയ്താൽ എങ്ങനെ ഡിഎം വരും?', [('A', 'wide', 'സുരേഷേ, റീൽസിൽ ആളുകൾ കമന്റ് ചെയ്യുമ്പോൾ ഓട്ടോമാറ്റിക് ആയി മെസ്സേജ് പോകും.'), ('V', 'V', 'ബിനൂ, ഇത് എങ്ങനെയാണ് വർക്ക് ചെയ്യുന്നത്?'), ('A', 'A', 'ഇൻസ്റ്റാഗ്രാമിന്റെ ഔദ്യോഗിക പ്ലാറ്റ്\u200cഫോം വഴിയാണ് ഇത് ചെയ്യുന്നത്.'), ('V', 'wide', 'കമന്റ് ചെയ്യുന്നവരുമായി വേഗത്തിൽ കണക്റ്റ് ആകാം.')],
 'വ്യാപാരം എളുപ്പമാക്കാൻ\nഇത് ഉപയോഗിക്കൂ', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റാഗ്രാം കമന്റുകൾ വഴി ഓട്ടോമാറ്റിക് ആയി ഡിഎം അയക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരങ്ങൾ കട നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to automatically send DMs through Instagram comments. Send this to a friend who runs a shop.',
 cap_mg='Instagram comments vazhi automatic aayi DM ayakkunnathu engane enn nokku. Ee vivarangal kada nadathunna suhruthinu ayachu kodukku.')
