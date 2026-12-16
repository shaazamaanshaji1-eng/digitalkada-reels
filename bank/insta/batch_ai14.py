# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd061', 'coach', 'B', 'classroom', 'രാത്രി വന്ന ഡിഎമ്മിന് എങ്ങനെ റിപ്ലൈ?', [('A', 'wide', 'ആദർശേ, രാത്രി വൈകി വരുന്ന ഡിഎമ്മുകൾക്ക് എങ്ങനെ മറുപടി നൽകും?'), ('V', 'V', 'നിമ്മീ, ഓട്ടോമേഷൻ വഴി തനിയെ മറുപടി അയക്കാൻ സാധിക്കും.'), ('A', 'A', 'ഉറങ്ങുമ്പോൾ പോലും ഇത് വർക്ക് ചെയ്യുമോ?'), ('V', 'wide', 'തീർച്ചയായും, കസ്റ്റമർ ചോദിക്കുന്ന ചോദ്യത്തിന് ഉടൻ മറുപടി പോകും.'), ('V', 'V', 'എന്നാൽ മെസ്സേജ് അയച്ചതിനു ശേഷം ഇരുപത്തിനാല് മണിക്കൂർ സമയ പരിധിയുണ്ട്.'), ('A', 'wide', 'സമയം ശ്രദ്ധിക്കണം എന്ന് മനസ്സിലായി.')],
 'ഇരുപത്തിനാല് മണിക്കൂർ\nസമയ പരിധി.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='രാത്രിയിൽ വരുന്ന സന്ദേശങ്ങൾക്ക് എങ്ങനെ കൃത്യമായി മറുപടി നൽകാം? ഓട്ടോമേഷൻ വഴി കസ്റ്റമേഴ്സിന് ഉടൻ മറുപടി നൽകാൻ സാധിക്കും. സമയ പരിധികൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.',
 cap_en='How to reply properly to messages arriving at night? You can reply instantly to customers through automation. Keep time limits in mind.',
 cap_mg='Rathriyil varunna messages-nukku engane sariyaayi reply nalkam? Automation vazhi customers-nukku udan reply nalkan sadhikkum. Time limits arinju pravarthikkuka.')
