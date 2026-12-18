# aic: written by a free AI (openrouter / google/gemma-4-26b-a4b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd130', 'shop_owner', 'A', 'home', 'എഐ വഴി ബിസിനസ് കണ്ടന്റ് തനിയെ വരുമോ?', [('A', 'wide', 'അരുണേ, എഐ വഴി ബിസിനസ് കണ്ടന്റ് തനിയെ വരുമോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ഒരു സിസ്റ്റം ഉണ്ടാക്കിയാൽ സാധ്യമാണ്.'), ('A', 'A', 'എങ്ങനെയാണ് അത് ചെയ്യുന്നത്?'), ('V', 'wide', 'ഐഡിയകൾക്കും ക്യാപ്ഷനും എഐ ഉപയോഗിക്കാം.'), ('V', 'V', 'അതിനെ ഷെഡ്യൂൾ ചെയ്താൽ കണ്ടന്റ് തനിയെ വരും.'), ('A', 'wide', 'ശരി, ഞാൻ ഒരു സിസ്റ്റം പ്ലാൻ ചെയ്യാം.')],
 'സിസ്റ്റം ഉണ്ടെങ്കിൽ\nസമയം ലാഭിക്കാം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ ഉപയോഗിച്ച് ബിസിനസ് കണ്ടന്റ് ഓട്ടോമേറ്റ് ചെയ്യാൻ സാധിക്കും. ഒരു ശരിയായ സിസ്റ്റം ഉണ്ടെങ്കിൽ ഇത് എളുപ്പമാണ്. നിങ്ങൾ ഓട്ടോമേഷൻ ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='You can automate business content using AI. It is easy if you have the right system. Do you use automation?',
 cap_mg='AI upayogichu business content automate cheyyan sadhikkum. Oru shariyaya system undenkil ithu eluppamanu. Ningal automation upayogikkunundo?')
