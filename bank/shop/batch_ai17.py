# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt084', 'home_baker', 'B', 'home', 'ഇത് കൂട്ടുകാരിക്ക് ഉടൻ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്നും പലഹാരങ്ങൾ ഉണ്ടാക്കി വിൽക്കാൻ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ നോക്കുവാ.'), ('V', 'V', 'സ്നേഹേ, ഫോട്ടോയും വിലയും സ്റ്റോക്ക് വിവരങ്ങളും ആദ്യം തയ്യാറാക്കണം.'), ('A', 'A', 'ഡെലിവറി എങ്ങനെ ചെയ്യും?'), ('V', 'wide', 'ഷിപ്പിംഗ് പ്ലാനും ഓർഡർ നോട്ടിഫിക്കേഷനും കൃത്യമായി വെക്കണം.'), ('V', 'V', 'സ്വന്തം ലിങ്ക് ഉണ്ടെങ്കിൽ കസ്റ്റമേഴ്സിന് ഓർഡർ തരാൻ എളുപ്പമാണ്.'), ('A', 'wide', 'ഞാൻ ഈ കൂട്ടുകാരിക്ക് ഇത് അയച്ചു കൊടുക്കാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരിക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='വീട്ടിൽ നിന്ന് ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരിക്ക് ഇത് അയച്ചു കൊടുക്കൂ. ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ എന്തൊക്കെ തയ്യാറാക്കണം എന്ന് കാണുക.',
 cap_en='Send this reel to your friend who wants to start a home business. See what is needed to set up an online shop.',
 cap_mg='Veettil ninnu business thudangamennu karuthunna kootukaarikku ithu send cheyyoo. Online shop thudangaan ennu ariyendathu.')

