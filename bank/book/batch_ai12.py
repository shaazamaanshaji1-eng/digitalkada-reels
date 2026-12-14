# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd060', 'salon', 'B', 'shop', 'സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ് വേണോ?\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ തിരക്ക് കാരണം സമയം തെറ്റാറുണ്ടോ?'), ('V', 'V', 'ബിനൂ, സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെയാണ് സെറ്റ് ചെയ്യുന്നത്?'), ('A', 'A', 'ഓരോരുത്തർക്കും സമയം കൃത്യമായി നൽകാം.'), ('V', 'wide', 'സ്റ്റാഫ് കലണ്ടറും ഒരേ സ്ഥലത്ത് കാണാം.')],
 'കൃത്യമായ സമയം\nബിസിനസിന് നല്ലതാണ്', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ സെറ്റ് ചെയ്യാം എന്ന് നോക്കാം. ഓരോരുത്തർക്കും സമയം കൃത്യമായി നൽകാൻ ഇത് സഹായിക്കും.',
 cap_en='Want slot booking for your salon? Learn how to manage time properly for your customers.',
 cap_mg='Saloon-il slot booking engane set cheyyam ennu nokkam. Oruvarukkum samayam kshithamaayi nalkam.')
