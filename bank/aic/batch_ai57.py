# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd264', 'shop_owner', 'B', 'shop', 'Help me plan', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ ഷോപ്പിലേക്ക് ആളുകളെ എത്തിക്കാൻ ഒരു പ്ലാൻ വേണം.'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ ഷോപ്പിന്റെ ലക്ഷ്യങ്ങൾ വ്യക്തമാക്കണം.'), ('A', 'A', 'അതിന് എവിടെ തുടങ്ങണം?'), ('V', 'wide', 'ഉൽപ്പന്നങ്ങളും സർവീസുകളും കൃത്യമായി ലിസ്റ്റ് ചെയ്യുക.'), ('V', 'V', 'പിന്നെ ആവശ്യമായ ഡിജിറ്റൽ ടൂളുകൾ തിരഞ്ഞെടുക്കുക.'), ('A', 'wide', 'ഈ പ്ലാൻ എങ്ങനെ തയ്യാറാക്കണമെന്ന് നോക്കാം.')],
 'കൃത്യമായ പ്ലാൻ ഉണ്ടെങ്കിൽ\nബിസിനസ് വളർത്താം', topics.CTAS['aic'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പിനായി എങ്ങനെ ഒരു പ്ലാൻ ഉണ്ടാക്കാം? ബിസിനസ് വളർത്താൻ സഹായിക്കുന്ന വഴികൾ.',
 cap_en='How to plan for your online shop. Simple steps to get started.',
 cap_mg='Online shop-inayi engane oru plan undakkam?')

duo('acd265', 'busy_owner', 'A', 'office', 'How does automated DM work?', [('A', 'wide', 'രാഹുലേ, മെസ്സേജുകൾക്ക് മറുപടി നൽകാൻ സിസ്റ്റം വേണം.'), ('V', 'V', 'നേഹേ, ഓട്ടോമേറ്റഡ് DM വഴി സ്ഥിരം ചോദിക്കുന്ന ചോദ്യങ്ങൾക്ക് മറുപടി നൽകാം.'), ('A', 'A', 'അത് എങ്ങനെ പ്രവർത്തിക്കും?'), ('V', 'wide', 'കസ്റ്റമർ അയക്കുന്ന വാക്കുകൾക്ക് അനുസരിച്ച് സിസ്റ്റം റിപ്ലൈ ചെയ്യും.'), ('V', 'V', 'സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇത് ബിസിനസിന് വളരെ ഉപകാരപ്പെടും.')],
 'ഓട്ടോമേറ്റഡ് DM വഴി\nസമയം ലാഭിക്കാം', topics.CTAS['aic'][0], theme='new',
 cap_ml='ഓട്ടോമേറ്റഡ് ഡിഎം എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്? ബിസിനസിലെ സമയം ലാഭിക്കാൻ ഇത് എങ്ങനെ സഹായിക്കും?',
 cap_en='How automated direct messages work. Save time in your business.',
 cap_mg='Automated DM engane aanu pravarthikkunnathu?')

