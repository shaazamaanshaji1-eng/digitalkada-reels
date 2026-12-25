# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd212', 'new_business', 'B', 'canteen', 'ബിസിനസ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ എന്തിന്?', [('A', 'wide', 'അമലേ, പുതിയ സംരംഭത്തിന് ഉടൻ തന്നെ ഡൊമെയ്ൻ വേണോ?'), ('V', 'V', 'ആതിരേ, തുടക്കം മുതലേ സ്വന്തം പേരിൽ ഡൊമെയ്ൻ എടുക്കുന്നത് നല്ലതാണ്.'), ('A', 'A', 'ഇത് എന്ത് ഗുണമാണ് തരുന്നത്?'), ('V', 'wide', 'ബ്രാൻഡിന്റെ പേര് ഓൺലൈനിൽ ഉറപ്പിച്ച് നിർത്താം.'), ('V', 'V', 'മറ്റുള്ളവർ ആ പേര് എടുക്കാതെ സംരക്ഷിക്കുകയും ചെയ്യാം.'), ('A', 'wide', 'ഞാൻ എന്റെ ബിസിനസ് പേരിൽ ഡൊമെയ്ൻ നോക്കാം.')],
 'ബിസിനസ് പേര് കിട്ടാൻ\nഡൊമെയ്ൻ നേരത്തെ ബുക്ക് ചെയ്യൂ', topics.CTAS['care'][0], theme='new',
 cap_ml='സുഹൃത്തേ, നിങ്ങൾ പുതിയൊരു സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരനാണോ? ഈ വിവരം അദ്ദേഹത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this reel with a friend who is starting a new business to help them secure their domain name early.',
 cap_mg='Suhruthe, ningal puthiyoru sanrambam thudangunna kootukaranano? Ithu avanukku ayachu kodukkuka.')

