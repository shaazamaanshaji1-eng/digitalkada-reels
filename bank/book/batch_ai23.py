# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd102', 'salon', 'A', 'shop', 'സലൂൺ ബുക്കിംഗ് ഫോണിൽ എടുത്ത് മടുത്തോ?', [('A', 'wide', 'സുരേഷേ, ഫോൺ കോഡ് വഴി മാത്രം സലൂൺ ബുക്കിംഗ് എടുക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ബിനൂ, ഫോൺ കോൾ മാറ്റി ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് ആക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ചെയ്യേണ്ടത് എന്ന് പറയാമോ?'), ('V', 'wide', 'കസ്റ്റമർക്ക് ഫ്രീയായ സമയം നോക്കി ഓൺലൈനിൽ ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'സ്റ്റാഫിന്റെ കലണ്ടറും ഇതിലൂടെ എളുപ്പം മാനേജ് ചെയ്യാം.'), ('A', 'wide', 'ഇതുവഴിയുള്ള ബുക്കിംഗ് എനിക്ക് എളുപ്പമായി തോന്നുണ്ട്.')],
 'ഫോൺ കോൾ വേണ്ട\nസ്ലോട്ട് ഓൺലൈൻ ആക്കൂ', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഫോണിൽ വിളിച്ച് ബുക്കിംഗ് എടുത്ത് മടുത്തോ? ഓൺലൈൻ സ്ലോട്ട് ബുക്കിംഗ് സിസ്റ്റം എങ്ങനെ സെറ്റ് ചെയ്യാം എന്ന് നോക്കൂ.',
 cap_en='Tired of taking salon bookings over the phone? Switch to a simple online slot booking system.',
 cap_mg='Phone-il vili妇女 booking eduthu madutho? Online slot booking system engane set cheyyam enn nokku.')

duo('bkd104', 'homestay', 'A', 'hotellobby', 'ഹോംസ്റ്റേയിൽ ഡബിൾ ബുക്കിംഗ് വരാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ഹോംസ്റ്റേയിൽ പലപ്പോഴും ഒരേ ദിവസത്തേക്ക് ഡബിൾ ബുക്കിംഗ് വരാറുണ്ട്.'), ('V', 'V', 'നീതൂ, ഡിജിറ്റൽ ബുക്കിംഗ് സിസ്റ്റം ഉപയോഗിച്ചാൽ ഈ പ്രശ്നം തീരും.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ഡബിൾ ബുക്കിംഗ് തടയുന്നത്?'), ('V', 'wide', 'ഒരു ദിവസം ബുക്ക് ചെയ്താൽ ആ സ്ലോട്ട് ഓട്ടോമാറ്റിക്കായി ബ്ലോക്കാകും.'), ('V', 'V', 'പിന്നെ ആർക്കും ആ സമയത്ത് ബുക്ക് ചെയ്യാൻ പറ്റില്ല.'), ('A', 'wide', 'ഇതുവഴി വലിയ അബദ്ധങ്ങൾ ഒഴിവാക്കാം.')],
 'ഡബിൾ ബുക്കിംഗ് വേണ്ട\nസിസ്റ്റം മാറ്റൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='ഹോംസ്റ്റേ നടത്തിപ്പിൽ ഡബിൾ ബുക്കിംഗ് വന്ന് തലവേദനയാണോ? ഈ ഡിജിറ്റൽ വഴി ഒന്ന് നോക്കൂ.',
 cap_en='Facing double bookings at your homestay? Here is how to avoid booking clashes permanently.',
 cap_mg='Homestay nadathippil double booking vannu thalavedanayo? Ithu pole cheythu nookku.')
