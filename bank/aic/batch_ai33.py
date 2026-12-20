# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd152', 'busy_owner', 'B', 'cafe', 'AI-ക്ക് റൂൾസ് കൊടുത്തില്ലെങ്കിൽ എന്ത്?', [('A', 'wide', 'റോഷാ, AI-ക്ക് കൃത്യമായ നിർദ്ദേശങ്ങൾ കൊടുത്തില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആൽവിനേ, അത് ഒപ്പമുള്ള കാര്യങ്ങൾ ആവർത്തിക്കുകയോ തെറ്റുകൾ വരുത്തുകയോ ചെയ്യാം.'), ('A', 'A', 'അത് പേജിനെ ബാധിക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും, പറയേണ്ടതും പറയാൻ പാടില്ലാത്തതും നമ്മൾ വ്യക്തമായി പറഞ്ഞു കൊടുക്കണം.'), ('V', 'V', 'വ്യക്തമായ റൂൾസ് ഇല്ലാതെ ഓട്ടോമേഷൻ ചെയ്യരുത്.'), ('A', 'wide', 'ഞാൻ ആദ്യം റൂൾസ് സെറ്റ് ചെയ്യാം.')],
 'AI റൂൾസ് നൽകുക\nഅബദ്ധങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['aic'][0], theme='new',
 cap_ml='AI-ക്ക് റൂൾസ് കൊടുത്തില്ലെങ്കിൽ എന്ത് സംഭവിക്കും? ബിസിനസ് പേജിൽ ഇത് വളരെ പ്രധാനമാണ്. നിങ്ങളുടെ പേജിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en="What happens if you don't give rules to AI? This is very important for business pages. Do you check this on your page?",
 cap_mg='AI-kku rules koduthillenkil enthu sambhavikkum? Business page-il ith valare pradhanamanu. Ningalude page-il ith sradhikarundo?')
