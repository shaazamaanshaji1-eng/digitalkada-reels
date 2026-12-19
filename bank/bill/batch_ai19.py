# bill: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld086', 'shop_owner', 'B', 'canteen', 'ബില്ലുകൾ ഓൺലൈനായി സൂക്ഷിച്ചാൽ\nഎന്താണ് ഗുണം?', [('A', 'wide', 'അമലേ, എല്ലാ ബില്ലുകളും ഡിജിറ്റൽ ആയി സൂക്ഷിക്കണം എന്ന് പറയുന്നത് എന്തിനാണ്?'), ('V', 'V', 'ആതിരേ, പഴയ കണക്കുകൾ എപ്പോൾ വേണമെങ്കിലും സെർച്ച് ചെയ്ത് കണ്ടുപിടിക്കാൻ എളുപ്പമാണ്.'), ('A', 'A', 'അതുകൊണ്ട് ടാക്സ് ഫയലിംഗിന് സഹായം കിട്ടുമോ?'), ('V', 'wide', 'തീർച്ചയായും, മാസാമാസമുള്ള റിപ്പോർട്ടുകൾ ഒരു ക്ലിക്കിൽ ഡൗൺലോഡ് ചെയ്യാം.'), ('V', 'V', 'പേപ്പർ ബില്ലുകൾ നഷ്ടപ്പെടുമോ എന്ന പേടിയും വേണ്ട.'), ('A', 'wide', 'ശരിയാണ്, എന്നാലിനി എല്ലാം ഡിജിറ്റൽ ആക്കാം.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിലെ ബില്ലുകൾ ഡിജിറ്റൽ ആക്കുന്നത് വഴി കണക്കുകൾ കൂടുതൽ വ്യക്തമാകും. ഇത് നഷ്ടപ്പെടാനുള്ള സാധ്യതയും കുറവാണ്. പുതിയ ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Digitizing your shop's bills makes accounting clear and safe. No risk of losing paper bills. Send this to someone starting a new shop.",
 cap_mg='Bills digital akkunnathu vazhi kanakkukal vyakthamakkunnu. Puthiya shop thudangunna kootukaranu ithu ayachu kodukkoo.')

