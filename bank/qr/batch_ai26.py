# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd131', 'bakery', 'B', 'shop', 'ആപ്പുകൾ ഇല്ലാതെ മെനു ഫോണിൽ കാണാമോ?', [('A', 'wide', 'സുരേഷേ, ആപ്പുകൾ ഇല്ലാതെ മെനു ഫോണിൽ കാണാമോ?'), ('V', 'V', 'ബിനൂ, ക്യൂആർ സ്കാൻ ചെയ്താൽ ബ്രൗസറിൽ തുറക്കാം.'), ('A', 'A', 'ഫോൺ സ്റ്റോറേജ് കുറവായവർക്ക് പ്രശ്നമാകുമോ?'), ('V', 'wide', 'ഒന്നും ഡൗൺലോഡ് ചെയ്യേണ്ടി വരില്ല.'), ('V', 'V', 'ഏത് ഫോണിലും ഇത് എളുപ്പത്തിൽ വർക്ക് ചെയ്യും.'), ('A', 'wide', 'ഇത് വളരെ സൗകര്യപ്രദമാണ്.')],
 'ആപ്പുകൾ വേണ്ട\nസ്കാൻ ചെയ്ത് നോക്കാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='യാതൊരു ആപ്പും ഡൗൺലോഡ് ചെയ്യാതെ കസ്റ്റമർക്ക് മെനു കാണാൻ ഈ വഴി ഉപയോഗിക്കാം.',
 cap_en='View menus instantly on any phone without downloading extra apps.',
 cap_mg='Aappukal onnum illathe thanne menu phone-il kanam.')
