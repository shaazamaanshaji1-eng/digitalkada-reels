# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd170', 'home_baker', 'B', 'cafe', 'ഹോം ബേക്കർമാർക്ക് ശരിക്കും\nവെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'റോഷാ, എനിക്ക് ഇൻസ്റ്റഗ്രാമിൽ ഓർഡർ വരുന്നുണ്ട്. പിന്നെന്തിനാണ് വെബ്സൈറ്റ്?'), ('V', 'V', 'ആൽവിനേ, ഓർഡറുകൾ കൂടുമ്പോൾ ഓരോ മെസ്സേജിനും മറുപടി കൊടുക്കാൻ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'അത് ശരിയാണ്, പലപ്പോഴും ഡീറ്റെയിൽസ് ചോദിക്കുമ്പോഴേക്കും സമയം പോകും.'), ('V', 'wide', 'വെബ്സൈറ്റിൽ മെനുവും വിലയും ഫോട്ടോയും നോക്കി ആർക്കും പെട്ടെന്ന് ഓർഡർ ചെയ്യാം.'), ('V', 'V', 'കൂടാതെ ഏത് ദിവസം കേക്ക് വേണം എന്നതും കസ്റ്റമർക്ക് തന്നെ തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'അപ്പോൾ പേയ്മെന്റ് ഒക്കെ സൈറ്റിൽ തന്നെ നടക്കുമോ?'), ('V', 'wide', 'അതെ, അഡ്വാൻസ് തുക വാങ്ങി ഓർഡർ ഉറപ്പിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'എങ്കിൽ ജോലി ഭാരം കുറയുമല്ലോ.')],
 'സമയം ലാഭിക്കാൻ\nവെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം വഴി ഓർഡർ എടുക്കുന്ന ഹോം ബേക്കർമാർക്ക് ഒരു വെബ്സൈറ്റ് നൽകുന്ന ഗുണങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? കൂടുതൽ വിവരങ്ങൾ താഴെ.',
 cap_en='Do home bakers really need a website if they get orders on Instagram? Discover how a website can save your time.',
 cap_mg='Instagram vazhi order edukkunna home baker-markku oru website nalkunna gunangal enthoakke? Kooduthal ariyan ee video kaanuka.')
