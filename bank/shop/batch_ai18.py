# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd088', 'boutique', 'A', 'shop', 'ഓൺലൈൻ ഷോപ്പിൽ ഓർഡർ എങ്ങനെ കിട്ടും?', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ ഷോപ്പിൽ ഓർഡർ എങ്ങനെ കിട്ടും?'), ('V', 'V', 'ബിനൂ, ഓർഡർ വന്നാൽ നോട്ടിഫിക്കേഷൻ കിട്ടും.'), ('A', 'A', 'അത് ആര് നോക്കും?'), ('V', 'wide', 'ദിവസവും ഓർഡർ നോക്കാൻ ഒരാൾ വേണം.'), ('V', 'V', 'സ്റ്റോക്ക് വിവരങ്ങളും നോക്കണം.'), ('A', 'wide', 'അത് ഞാൻ ശ്രദ്ധിക്കാം.')],
 'ഓർഡർ നോട്ടിഫിക്കേഷൻ\nശ്രദ്ധയോടെ കൈകാര്യം ചെയ്യുക', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഇത് പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരിക്കു ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this immediately to your friend who is starting a new business.',
 cap_mg='Ithu puthiya business thudangunna ningalude koottukaariku udan ayachu kodukkoo.')

