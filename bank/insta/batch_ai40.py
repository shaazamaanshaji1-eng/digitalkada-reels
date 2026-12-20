# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd170', 'clinic', 'A', 'office', 'രാത്രി വന്ന DM-nu ആറു മറുപടി നൽകും?', [('A', 'wide', 'രാഹുലേ, രാത്രി വൈകി വരുന്ന മെസ്സേജുകൾക്ക് എങ്ങനെ പെട്ടെന്ന് മറുപടി നൽകും?'), ('V', 'V', 'നേഹേ, ഓട്ടോമേറ്റഡ് ആയ സംവിധാനങ്ങൾ വഴി രാത്രിയിലും റിപ്ലൈ അയക്കാൻ സാധിക്കും.'), ('A', 'A', 'അത് പേടിക്കേണ്ട കാര്യമുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, മെസ്സേജ് അയക്കുന്നവർക്ക് പെട്ടെന്ന് വിവരം ലഭിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'എന്നാൽ 24 മണിക്കൂർ പരിധിക്കുള്ളിൽ മാത്രമേ തുടർ സന്ദേശങ്ങൾ അയക്കാൻ പറ്റൂ.'), ('A', 'wide', 'അപ്പോൾ സമയപരിധി ശ്രദ്ധിക്കണം അല്ലേ?')],
 '24 മണിക്കൂർ ലിമിറ്റ് അറിയുക.\nകൃത്യസമയത്ത് മറുപടി നൽകുക.', topics.CTAS['insta'][0], theme='crm',
 cap_ml='രാത്രി വരുന്ന അന്വേഷണങ്ങൾക്ക് ഓട്ടോമേഷൻ വഴി മറുപടി നൽകാം. എന്നാൽ 24 മണിക്കൂർ പരിധി ഓർമ്മയിൽ വെക്കുക. നിങ്ങളുടെ പേജിൽ ഇത് ട്രൈ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Automate replies to late-night messages easily, keeping the 24-hour limit in mind. Have you tried setting this up for your page yet?',
 cap_mg='Raathri varunna messages-nu ottomation vazhi reply kodukkam. 24 hour limit ariyamo?')
