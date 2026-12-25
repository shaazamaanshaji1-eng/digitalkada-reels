# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkt171', 'homestay', 'B', 'hotellobby', '3 കാര്യം: ഹോംസ്റ്റേ ബുക്കിംഗ് സിസ്റ്റം', [('A', 'wide', 'ജെയ്സൺ, 3 കാര്യം: ഹോംസ്റ്റേ ബുക്കിംഗ് സിസ്റ്റം'), ('V', 'V', 'നീതൂ, സ്ലോട്ട് ലെങ്ത്, ക്യാൻസലേഷൻ റൂൾ നോക്കണം.'), ('A', 'A', 'അഡ്വാൻസ് പേമെന്റ് എടുക്കുന്നത് എങ്ങനെയ십?'), ('V', 'wide', 'പദ്ധതി അനുസരിച്ച് അഡ്വാൻസ് വ്യവസ്ഥകൾ മാറ്റാം.'), ('V', 'V', 'എല്ലാ ബുക്കിംഗും ഒറ്റ ഡാഷ്\u200cബോർഡിൽ കാണാം.'), ('A', 'wide', 'ഞാൻ ഇത് എന്റെ ഹോംസ്റ്റേയിൽ പരീക്ഷിക്കാം.')],
 'ഹോംസ്റ്റേ ബുക്കിംഗ്\nകൂടുതൽ എളുപ്പമാക്കൂ', topics.CTAS['book'][0], theme='tip',
 cap_ml='ഹോംസ്റ്റേയിൽ ബുക്കിംഗ് സിസ്റ്റം തുടങ്ങും മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെ?',
 cap_en='3 things to keep in mind before setting up a booking system for your homestay.',
 cap_mg='Homestay booking system thudangum munpu sradhikkenda 3 karyangal ithaanu.')
