# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd049', 'shop_owner', 'B', 'shop', 'നിങ്ങളുടെ സുഹൃത്ത് ഷോപ്പ് തുടങ്ങുന്നു.', [('A', 'wide', 'സുരേഷേ, എന്റെ സുഹൃത്ത് പുതിയൊരു ഷോപ്പ് തുടങ്ങുന്നുണ്ട്.'), ('V', 'V', 'ബിനൂ, അവർക്ക് ഇൻസ്റ്റാഗ്രാം പേജ് തീർച്ചയായും വേണം.'), ('A', 'A', 'അവർക്ക് ഇത് എങ്ങനെ ഉപയോഗിക്കാം?'), ('V', 'wide', 'ഓട്ടോമേഷൻ വഴി ഉപഭോക്താക്കളുമായി ബന്ധപ്പെടാം.'), ('V', 'V', 'സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം അവന് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ സംരംഭങ്ങൾക്ക്\nഇത് അയച്ചു കൊടുക്കൂ.', topics.CTAS['insta'][0], theme='new',
 cap_ml='പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is starting a new shop in Kerala.',
 cap_mg='Puthiya shop thudangunna ningalude frindinu ee reel send cheyyu.')

