# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apt171', 'delivery_business', 'A', 'shop', '3 കാര്യം: ആപ്പ് ചെയ്യും മുൻപ് ചോദിക്കൂ', [('A', 'wide', 'സുരേഷേ, ആപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ\nഏത് 3 കാര്യങ്ങൾ നോക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം കസ്റ്റമർക്ക് ഇത്\nഎത്രത്തോളം ഉപയോഗമുണ്ട്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം\nഎന്താണ്?'), ('V', 'wide', 'ആൻഡ്രോയിഡ്, ഐഫോൺ\nരണ്ടിലും വേണോ എന്നത്.'), ('V', 'V', 'പിന്നെ പുതിയ ഫോൺ\nവെർഷൻ അനുസരിച്ചുള്ള അപ്ഡേറ്റ്.'), ('A', 'wide', 'ഇത് മനസ്സിലായാൽ\nതീരുമാനങ്ങൾ എളുപ്പമാണ്.')],
 'ചോദ്യങ്ങൾ ചോദിച്ച ശേഷം\nതുടങ്ങുക', topics.CTAS['app'][0], theme='tip',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങളുടെ ബിസിനസിന് ഇത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='Ask these three things before building an app. See how it fits your business.',
 cap_mg='App nirmikkunnathinu munpu ee moonu karyangal chodichu manasılakkuka. Ningalude business-nu ithu enganeyennu nokku.')
