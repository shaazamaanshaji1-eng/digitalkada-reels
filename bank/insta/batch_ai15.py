# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd064', 'coach', 'A', 'classroom', 'രാത്രി വന്ന DM-ന് ആര് റിപ്ലൈ നൽകും?', [('A', 'wide', 'ആദർശേ, രാത്രി വരുന്ന മെസ്സേജുകൾക്ക് എങ്ങനെ മറുപടി നൽകും?'), ('V', 'V', 'നിമ്മീ, ഓട്ടോമേഷൻ വഴി രാത്രിയും മറുപടി നൽകാൻ കഴിയും.'), ('A', 'A', 'അതൊരു വലിയ ആശ്വാസമാണല്ലോ.'), ('V', 'wide', 'പക്ഷേ ഇരുപത്തിനാല് മണിക്കൂർ ലിമിറ്റ് ശ്രദ്ധിക്കണം.'), ('V', 'V', 'അതിനു ശേഷമുള്ള റിപ്ലൈകൾ മാനുവൽ ആയി ചെയ്യേണ്ടി വരും.'), ('A', 'wide', 'ഇത് ഞാൻ ശ്രദ്ധിക്കാം.')],
 'രാത്രിയും വരും\nകൃത്യമായ മറുപടി', topics.CTAS['insta'][0], theme='crm',
 cap_ml='രാത്രി സമയത്തെ ഡിഎം സന്ദേശങ്ങൾക്ക് എങ്ങനെ കൃത്യമായി മറുപടി നൽകാം? ഈ ഓട്ടോമേഷൻ വഴി സമയം ലാഭിക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='How to reply to DM messages during the night? Save time with this automation. Ask your questions below.',
 cap_mg='Rathri samayathe DM sandeshangalkku engane krithyamaayi marupadi nalkam? Ee automation vazhi samayam labhikkoo. Ningalude sangshayangal thazhe chodikkoo.')
