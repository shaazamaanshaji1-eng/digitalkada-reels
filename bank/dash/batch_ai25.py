# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd127', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീമിന്റെ പ്രകടനം\nഒറ്റ സ്ക്രീനിൽ കാണണോ?', [('A', 'wide', 'രാഹുലേ, ഓരോ സെയിൽസ് സ്റ്റാഫും എത്ര കച്ചവടം കൊണ്ടുവരുന്നു എന്ന് എങ്ങനെ കൃത്യമായി അറിയാം?'), ('V', 'V', 'നേഹേ, അതിനായി ഒരു സെയിൽസ് ട്രാക്കിംഗ് ഡാഷ്ബോർഡ് ഉപയോഗിക്കാം.'), ('A', 'A', 'ഓരോരുത്തർക്കും കൊടുത്ത ടാർഗറ്റ് എത്ര പൂർത്തിയായി എന്ന് അതിൽ കാണുമോ?'), ('V', 'wide', 'കാണും. ആരൊക്കെയാണ് കൂടുതൽ എൻക്വയറികൾ ക്ലോസ് ചെയ്യുന്നത് എന്നും മനസ്സിലാക്കാം.'), ('V', 'V', 'ഡാറ്റ ഓട്ടോമാറ്റിക് ആയി അപ്ഡേറ്റ് ആകുന്നത് കൊണ്ട് കൃത്യത കൂടും.'), ('A', 'wide', 'ഇനി മുതൽ ആരെയും നേരിട്ട് വിളിച്ച് റിപ്പോർട്ട് ചോദിക്കേണ്ടി വരില്ലല്ലോ.')],
 'ടീമിന്റെ പ്രകടനം\nകൃത്യമായി വിലയിരുത്താം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീമിന്റെ പ്രകടനം വിലയിരുത്താൻ ഇനി ഫോൺ കോളുകൾ വേണ്ട. ഒരു ഡാഷ്ബോർഡ് വഴി ഓരോ സ്റ്റാഫിന്റെയും ടാർഗറ്റും നേട്ടങ്ങളും തത്സമയം നിരീക്ഷിക്കാം. ബിസിനസ് കാര്യക്ഷമത വർദ്ധിപ്പിക്കാൻ ഇത് സഹായിക്കും. ഈ ഫീച്ചർ നിങ്ങൾക്ക് ആവശ്യമുണ്ടോ?',
 cap_en="Track your sales team's performance without constant follow-ups. A real-time dashboard shows targets achieved and leads closed by each staff member. Ready to improve your team efficiency?",
 cap_mg='Sales team-inte performance evaluate cheyyaan dashboard upayogikkaam. Oro staff-inteyum target status live aayi kaanaam. Ningalude team-inu ithu upakaarappadumo?')
