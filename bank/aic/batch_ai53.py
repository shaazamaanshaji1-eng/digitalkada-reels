# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd246', 'shop_owner', 'A', 'shop', 'ഗ്രാഫിക്സും ക്യാപ്ഷനും AI തനിയെ തരുമോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസിനായി ഗ്രാഫിക്സും ക്യാപ്ഷനും AI തനിയെ തരുമോ?'), ('V', 'V', 'ബിനൂ, അതെ, ഡ്രാഫ്റ്റുകളും ഐഡിയകളും പെട്ടെന്ന് കിട്ടും.'), ('A', 'A', 'അത് പേജിൽ നേരിട്ട് ഇടാമോ?'), ('V', 'wide', 'നേരിട്ട് ഇടുന്നതിന് മുൻപ് ഒന്നുറപ്പുവരുത്തണം.'), ('V', 'V', 'ഡിസൈനും വാചകങ്ങളും നമ്മുടെ ബ്രാഞ്ചിന് ചേരുമോ എന്ന് നോക്കണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഇനി ശ്രദ്ധിക്കാം.')],
 'സ്വയം തയ്യാറാക്കിയാലും\nഒന്ന് നോക്കണം', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ ടൂളുകൾ ഉപയോഗിച്ച് ഗ്രാഫിക്സും ക്യാപ്ഷനും ഉണ്ടാക്കുന്ന രീതി. വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Can AI create graphics and captions for your shop automatically? Comment below.',
 cap_mg='Graphicsum captionsum AI thaniye tharumo? Comment cheyyu.')
