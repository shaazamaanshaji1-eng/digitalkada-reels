# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd142', 'salon', 'B', 'shop', 'സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ് വേണോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ് വേണോ?'), ('V', 'V', 'ബിനൂ, ഉവ്വ്, സലൂൺ ട്യൂഷൻ-നു സ്ലോട്ട് ബുക്കിംഗ് നല്ലതാണ്.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'സ്ലോട്ട് നീളം, സ്റ്റാഫ് കലണ്ടർ എന്നിവ മുൻകൂട്ടി നിശ്ചയിക്കണം.'), ('V', 'V', 'റദ്ദാക്കാനുള്ള നിയമങ്ങളും വ്യക്തമായി വെക്കുക.'), ('A', 'wide', 'ഇത് തിരക്ക് കുറയ്ക്കാൻ സഹായിക്കും.')],
 'സ്ലോട്ട് ബുക്കിംഗ്\nതിരക്ക് കുറയ്ക്കും', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂൺ ട്യൂഷൻ-നു സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ സെറ്റ് ചെയ്യാം എന്ന് നോക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en="Let's see how to set up slot booking for salon and tuition. Ask your doubts below.",
 cap_mg='Salon tuition-nu slot booking engane set cheyyaamennu nokkaam. Ningalude doubt chodikkoo.')
