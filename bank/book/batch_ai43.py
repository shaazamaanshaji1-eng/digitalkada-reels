# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd183', 'salon', 'A', 'shop', 'സലൂണിൽ ഫോൺ വഴി ബുക്കിംഗ് ഒഴിവാക്കണോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ഫോൺ വഴി ബുക്കിംഗ് ഒഴിവാക്കണോ?'), ('V', 'V', 'ബിനൂ, അതെ, ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് പരീക്ഷിക്കാം.'), ('A', 'A', 'ഇതിന്റെ പ്രധാന നേട്ടം എന്താണ്?'), ('V', 'wide', 'ഉപഭോക്താക്കൾക്ക് എപ്പോൾ വേണമെങ്കിലും ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'സ്റ്റാഫുകൾക്ക് ദിവസത്തെ വിവരങ്ങൾ ഒരിടത്ത് കാണാം.'), ('A', 'wide', 'ഇത് സമയം ഒരുപാട് ലാഭിക്കും.')],
 'ഓൺലൈൻ ബുക്കിംഗ്\nസമയം ലാഭിക്കും', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂണുകളിൽ ഫോൺ വഴിയുള്ള ബുക്കിംഗുകൾക്ക് പകരം ഓൺലൈൻ സിസ്റ്റം എങ്ങനെ ഉപയോഗിക്കാം എന്ന് നോക്കൂ. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Replace phone bookings in salons with online slot booking systems. Leave your thoughts in comments.',
 cap_mg='Replace phone bookings in salons with online slot booking systems. Leave your thoughts in comments.')
