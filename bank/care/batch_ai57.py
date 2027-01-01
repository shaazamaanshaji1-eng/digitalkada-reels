# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd262', 'nri_business', 'A', 'home', 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്നോ?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്നോ?'), ('V', 'V', 'സ്നേഹേ, വെബ്സൈറ്റ് പ്ലാൻ ചെയ്യാം'), ('A', 'A', 'എങ്ങനെ തുടങ്ങണം?'), ('V', 'wide', 'ആദ്യം നല്ലൊരു ഡൊമെയ്ൻ എടുക്കുക'), ('V', 'V', 'ബിസിനസ് ആവശ്യങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക'), ('A', 'wide', 'ഞാൻ എന്റെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കാം')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയച്ചു തരൂ', topics.CTAS['care'][0], theme='new',
 cap_ml='നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്കായി ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to start a new business back home? Send this to your friend.',
 cap_mg='Send this to a friend starting a shop in Kerala.')

