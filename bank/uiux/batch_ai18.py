# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxt084', 'app_owner', 'A', 'canteen', 'സുഹൃത്ത് പുതിയ ഷോപ്പ് തുടങ്ങുമ്പോൾ', [('A', 'wide', 'അമലേ, എന്റെ സുഹൃത്ത് ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്നുണ്ട്.'), ('V', 'V', 'ആതിരേ, അവന് നല്ലൊരു വെബ്സൈറ്റ് ഡിസൈൻ വേണം.'), ('A', 'A', 'അവൻ എന്താണ് ആദ്യം ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഉപയോക്താക്കൾക്ക് എളുപ്പമുള്ള യുഐ ഡിസൈൻ.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ ഒരു പ്രോട്ടോടൈപ്പ് ഉണ്ടാക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് അവനു അയച്ചുകൊടുക്കാം.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='പുതിയ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചുകൊടൂ. ഡിസൈൻ തുടങ്ങും മുൻപ് ഈ കാര്യങ്ങൾ അറിയുന്നത് അവന് ഉപകാരപ്പെടും. ആർക്കാണ് ഇത് അയക്കേണ്ടത്?',
 cap_en='Share this with your friend who is starting a new online shop. Knowing this design tip will help them avoid mistakes. Who are you sharing this with?',
 cap_mg='Puthiya online shop thudangunna koottukaaran ithu ayachukodukku. Design thudangum munpu ithu ariyanam. Yaarukkithu anuppuvathu ennu chinthichu nokku?')

