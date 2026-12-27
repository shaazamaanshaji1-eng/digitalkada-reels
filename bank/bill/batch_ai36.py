# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld170', 'shop_owner', 'B', 'teashop', 'ഓൺലൈൻ ബില്ലിംഗ് സംവിധാനം എന്തിന്?', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈൻ ബില്ലിംഗ് സംവിധാനം എന്തിന്?'), ('V', 'V', 'അനൂ, കടയിലെ കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഇത് വേണം.'), ('A', 'A', 'പേപ്പർ ബില്ലിനേക്കാൾ മെച്ചമാണോ?'), ('V', 'wide', 'അതെ, നഷ്ടപ്പെടാനുള്ള സാധ്യത വളരെ കുറവാണ്.'), ('V', 'V', 'ആവശ്യക്കാർക്ക് വാട്സാപ്പിൽ അയച്ചു കൊടുക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'ഇത് സമയം ലാഭിക്കാൻ സഹായിക്കും.')],
 'ഡിജിറ്റൽ ബില്ലിംഗ് വഴി\nകണക്കുകൾ സൂക്ഷിക്കാം', topics.CTAS['bill'][0], theme='faq',
 cap_ml='കടകളിൽ എന്തിനാണ് ഓൺലൈൻ ബില്ലിംഗ് സംവിധാനം ഉപയോഗിക്കുന്നത്? ഇതിന്റെ പ്രധാന നേട്ടങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en="Why use an online billing system in your shop? Let's check out the benefits.",
 cap_mg='Online billing system kadayil enthukondu theerumanikkanam?')
