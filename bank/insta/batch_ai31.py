# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd135', 'clinic', 'B', 'home', 'രാത്രി വന്ന് ചേരുന്ന DM-ന് ആര് മറുപടി?', [('A', 'wide', 'അരുണേ, രാത്രിയിൽ വരുന്ന മെസ്സേജുകൾക്ക് ആര് മറുപടി നൽകും?'), ('V', 'V', 'സ്നേഹേ, ഓട്ടോമേഷൻ വഴി രാത്രിയിലും മറുപടി നൽകാം.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും സമയപരിധി ഉണ്ടോ?'), ('V', 'wide', 'അവസാന മെസ്സേജ് വന്ന് ഇരുപത്തിനാല് മണിക്കൂർ ആണ് സമയം.'), ('V', 'V', 'ഈ സമയപരിധി ഉള്ളതുകൊണ്ട് ശ്രദ്ധിച്ചു ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ഈ സമയം കൃത്യമായി പാലിക്കാം.')],
 'ഇരുപത്തിനാല് മണിക്കൂർ ലിമിറ്റ്\nഎപ്പോഴും ഓർക്കുക.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='രാത്രി വരുന്ന ഇൻസ്റ്റഗ്രാം മെസ്സേജുകൾ എങ്ങനെ കൈകാര്യം ചെയ്യും? കൃത്യമായ സമയപരിധി അറിഞ്ഞിരിക്കുക. നിങ്ങൾ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='How to handle night messages on Instagram? Keep the time limits in mind. Have you tried this?',
 cap_mg='Rathri varunna Instagram messages engane handle cheyyum? Time limit arinjirikku. Ningal ithu try cheythittundo?')

duo('igd137', 'restaurant', 'B', 'canteen', 'ഫോളോ ബോട്ടുകൾ അക്കൗണ്ടിനെ ബാധിക്കുമോ?', [('A', 'wide', 'അമലേ, ഫോളോവേഴ്സിനെ കൂട്ടാൻ ബോട്ടുകൾ ഉപയോഗിച്ചാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആതിരേ, അത് നിങ്ങളുടെ അക്കൗണ്ടിന്റെ സുരക്ഷയെ ബാധിക്കും.'), ('A', 'A', 'ഇൻസ്റ്റഗ്രാം ഇത് കണ്ടെത്തുമോ?'), ('V', 'wide', 'തീർച്ചയായും, വ്യാജ പ്രവർത്തനങ്ങൾ അവർ പെട്ടെന്ന് കണ്ടെത്തും.'), ('V', 'V', 'അക്കൗണ്ട് പൂട്ടിപ്പോകാൻ വരെ ഇത് കാരണമാകാം.'), ('A', 'wide', 'ഞാൻ ഇത്തരം ആപ്പുകൾ ഒന്നും ഉപയോഗിക്കില്ല.')],
 'വ്യാജ ബോട്ടുകൾ ഉപയോഗിച്ചാൽ\nഅക്കൗണ്ട് നഷ്ടപ്പെടാം.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഫോളോവേഴ്സിനെ കൂട്ടാൻ ബോട്ടുകൾ ഉപയോഗിക്കുന്നത് സുരക്ഷിതമാണോ? അക്കൗണ്ട് നഷ്ടപ്പെടാൻ ഇത് കാരണമാകാം. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Is it safe to use follow bots? It can risk your account. Tell us your thoughts.',
 cap_mg='Followersne koottan bots use cheyyunnathu safe ano? Account nashtappadan ithu karanamakam. Abhiprayam parayoo.')
