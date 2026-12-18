# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd092', 'owner_abroad', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ് വിൽപന ഫോണിൽ കാണാമോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ബിസിനസ് വിൽപന ഫോണിൽ കാണാമോ?'), ('V', 'V', 'ഷഹാനേ, ഡാഷ്ബോർഡ് വഴി ഫോണിൽ തത്സമയം കാണാം.'), ('A', 'A', 'ഇതിന് എവിടെയായാലും കുഴപ്പമില്ലല്ലോ?'), ('V', 'wide', 'ഇന്റർനെറ്റ് ഉണ്ടെങ്കിൽ എവിടെനിന്നും നോക്കാം.'), ('V', 'V', 'എല്ലാ കണക്കുകളും നിങ്ങളുടെ കൈയിലുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഗൾഫിലിരുന്ന് നോക്കിക്കോളാം.')],
 'എല്ലാ കണക്കുകളും\nഫോണിൽ കാണാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നാട്ടിലെ ഷോപ്പിലെ കച്ചവട കണക്കുകൾ ഗൾഫിലിരുന്ന് ഫോണിൽ തന്നെ കാണാം. ഈ വിവരം നാട്ടിൽ പുതിയ ഷോപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='View your home business sales right on your phone from anywhere. Send this to a friend starting a shop.',
 cap_mg='Naattile business sales phone-il kaanam. ee reel naattil shop thudangunna koottukaran anachukodukku.')

