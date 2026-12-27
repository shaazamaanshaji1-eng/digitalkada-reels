# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd204', 'salon', 'A', 'teashop', 'പുതിയ സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന്', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ സലൂൺ തുടങ്ങുന്ന എന്റെ സുഹൃത്തിന് ബുക്കിംഗ് എളുപ്പമാക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'അനൂ, അവന് ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് സിസ്റ്റം പരിചയപ്പെടുത്തി കൊടുക്കൂ.'), ('A', 'A', 'അത് എങ്ങനെയാണ് അവനെ സഹായിക്കുക?'), ('V', 'wide', 'ഫോൺ കോളുകൾ ഇല്ലാതെ തന്നെ കസ്റ്റമർക്ക് ഒഴിവുള്ള സമയം ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'എല്ലാ ബുക്കിംഗുകളും ഒരൊറ്റ സ്ഥലത്ത് കാണാനും സാധിക്കും.'), ('A', 'wide', 'ഈ വിവരം ഞാൻ അവന് ഉടൻ അയച്ചു കൊടുക്കാം.')],
 'പുതിയ സലൂൺ തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='പുതിയ സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വഴി ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം.',
 cap_en='Send this to a friend starting a new salon to help them set up a simple slot booking system.',
 cap_mg='Puthiya salon thudangunna suhruthinu ithu ayachu kodukoo. Ithu avanum romba sahayamakum.')

