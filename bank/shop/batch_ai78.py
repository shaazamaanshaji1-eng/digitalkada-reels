# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt342', 'boutique', 'A', 'shop', 'സുഹൃത്തിന് ഈ ഓൺലൈൻ ഷോപ്പ് വിവരം അയക്കൂ', [('A', 'wide', 'സുരേഷേ, പുതിയതായി ബൂട്ടീക്ക് തുടങ്ങുന്ന കൂട്ടുകാരന് എന്തെങ്കിലും ടിപ്പ് കൊടുക്കണോ?'), ('V', 'V', 'ബിനൂ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ആദ്യം ചില കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('V', 'wide', 'ഉൽപ്പന്നങ്ങളുടെ ഫോട്ടോയും സ്റ്റോക്കും കൃത്യമായി വെക്കണം.'), ('V', 'V', 'പേയ്മെന്റും ഡെലിവറിയും മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'ഈ വിവരം\nകൂട്ടുകാരിക്ക് അയക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='പുതിയതായി ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരിക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this helpful online shop tip to a friend who is starting a new business.',
 cap_mg='Puthiyതായി online shop thudangunna kuttukaarikku ithu ayachu kodukkoo.')

