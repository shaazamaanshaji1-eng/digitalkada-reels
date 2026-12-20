# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd135', 'salon', 'A', 'shop', 'ഫോണിൽ ബുക്കിംഗ് എടുത്ത് മടുത്തോ?\nഇതാണ് ശരിയായ വഴി.', [('A', 'wide', 'സുരേഷേ, ഫോണിൽ ബുക്കിംഗ് എടുത്ത് മടുത്തോ?'), ('V', 'V', 'ബിനൂ, കസ്റ്റമർക്ക് സ്വയം സ്ലോട്ട് തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ചെയ്യുക?'), ('V', 'wide', 'ഫ്രീയായ സമയം നോക്കി ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'കൺഫർമേഷനും റിമൈൻഡറും ഓട്ടോമാറ്റിക് വരും.'), ('A', 'wide', 'സമയം ഒരുപാട് ലാഭിക്കാം അല്ലേ?')],
 'ഫോൺ കോഡുകൾ കുറക്കാം\nസമയം ലാഭിക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഫോണിൽ ബുക്കിംഗ് എടുത്തു സമയം കളയേണ്ടി വരുന്നുണ്ടോ? ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് വഴി ഈ പ്രശ്നം എളുപ്പത്തിൽ പരിഹരിക്കാം. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ ഉപയോഗിക്കാം?',
 cap_en='Tired of taking bookings over the phone? Simplify the process with an online slot booking system. How do you manage appointments?',
 cap_mg='Phonil booking eduth madutho? Online slot booking vazhi ee presnam pariharikkam. Ningalude business-il ithu engane use cheyyam?')
