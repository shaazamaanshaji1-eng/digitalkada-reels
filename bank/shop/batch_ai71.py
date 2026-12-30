# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd315', 'boutique', 'A', 'office', 'ബൂട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റോ\nഅതോ ഇൻസ്റ്റഗ്രാം മതിയോ?', [('A', 'wide', 'രാഹുലേ, ബൂട്ടീക്കിന് ഇപ്പോൾ ഇൻസ്റ്റഗ്രാം പേജ് ഉണ്ടല്ലോ, പിന്നെ എന്തിനാ വെബ്സൈറ്റ്?'), ('V', 'V', 'നേഹേ, ഇൻസ്റ്റഗ്രാമിൽ നമ്മൾ എപ്പോഴും ആക്ടീവ് ആകണം, വെബ്സൈറ്റ് ആണെങ്കിൽ ഓട്ടോമാറ്റിക്കായി നടക്കും.'), ('A', 'A', 'അതായത് രാത്രി പന്ത്രണ്ട് മണിക്ക് ഒരാൾക്ക് ഡ്രസ്സ് എടുക്കണമെങ്കിൽ നടക്കുമോ?'), ('V', 'wide', 'തീർച്ചയായും, കസ്റ്റമർക്ക് സൈറ്റിൽ കയറി സ്റ്റോക്ക് നോക്കി അപ്പോൾ തന്നെ പണമടച്ച് ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'ഓരോരുത്തർക്കും മറുപടി കൊടുക്കാൻ കാത്തിരിക്കേണ്ടി വരില്ല എന്നതാണ് ഇതിന്റെ ഗുണം.'), ('A', 'wide', 'എങ്കിൽ ഇതൊന്ന് പ്ലാൻ ചെയ്യണമല്ലോ, എന്തൊക്കെയാണ് ആദ്യം വേണ്ടത്?')],
 'കസ്റ്റമർക്ക് എളുപ്പമായാൽ\nബിസിനസ് കൂടും', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ബൂട്ടീക്ക് നടത്തുന്നവർക്ക് സ്വന്തം വെബ്സൈറ്റ് വേണോ? ഇൻസ്റ്റഗ്രാം പേജിനൊപ്പം ഒരു ഓൺലൈൻ ഷോപ്പ് കൂടി ഉണ്ടെങ്കിൽ ബിസിനസ് എങ്ങനെ എളുപ്പമാക്കാം എന്ന് നോക്കാം. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Do boutiques need a website? Learn how an online shop can simplify your business alongside Instagram. Message us to know more.',
 cap_mg='Boutique nadathunnavarkku website venamo? Instagram paginu oppam oru online shop koodi undenkil business engane eluppamaakkam ennu nokkaam. Kooduthal ariyan message cheyyu.')
