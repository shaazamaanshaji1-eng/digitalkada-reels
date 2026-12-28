# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd205', 'salon', 'B', 'shop', 'No-show kurakkaan reminder', [('A', 'wide', 'സുരേഷേ, ബുക്ക് ചെയ്തിട്ട് ആളുകൾ\nവരാത്ത പ്രശ്നം ഉണ്ടോ?'), ('V', 'V', 'ബിനൂ, സലൂണുകളിൽ ഇത് പതിവാണ്.\nറിമൈൻഡർ അയക്കുകയാണ് വഴി.'), ('A', 'A', 'അത് എപ്പോൾ അയക്കണം?'), ('V', 'wide', 'സമയം ആകുന്നതിന് മുൻപ്\nഓട്ടോമാറ്റിക് സന്ദേശം പോകും.'), ('V', 'V', 'ഇതുവഴി ആളുകൾ വരാതിരിക്കുന്നത്\nവളരെ കുറയ്ക്കാം.'), ('A', 'wide', 'ഇത് ഉടൻ സെറ്റ് ചെയ്യണം.')],
 'സമയത്തിന് ആളുകൾ\nഎത്താൻ റിമൈൻഡർ', topics.CTAS['book'][0], theme='crm',
 cap_ml='ബുക്ക് ചെയ്തിട്ടും ആളുകൾ വരാത്ത പ്രശ്നത്തിന് പരിഹാരം. കൃത്യമായ റിമൈൻഡർ അയക്കുന്നത് എങ്ങനെ സഹായകരമാകുന്നു എന്ന് അറിയുക. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ചെയ്യാറുണ്ടോ?',
 cap_en='Solutions for when booked customers fail to show up. Learn how timely reminders help. Do you do this in your business?',
 cap_mg='Book cheythittu aalukal varatha prashnathinu pariharam. Reminder ayakkunnathu engane sahayamakum?')

duo('bkd207', 'consultant', 'B', 'gulfoffice', 'Phone-il booking eduthu maduthu?', [('A', 'wide', 'ആസിഫേ, ഫോണിൽ വിളിച്ച് ബുക്കിംഗ്\nഎടുത്ത് മടുത്തോ?'), ('V', 'V', 'ഷഹാനേ, അത് വലിയ സമയ നഷ്ടമാണ്,\nഓൺലൈൻ വഴിയാക്കാം.'), ('A', 'A', 'എങ്ങനെയാണ് ഇത് തുടങ്ങുക?'), ('V', 'wide', 'ഉപയോക്താക്കൾക്ക് നേരിട്ട്\nസമയം തിരഞ്ഞെടുക്കാം.'), ('V', 'V', 'സ്റ്റാഫുകൾക്ക് ഒരേ സമയം\nവിവരങ്ങൾ കാണാൻ പറ്റും.'), ('A', 'wide', 'ഇത് വളരെ സൗകര്യമാണ്.')],
 'ഫോൺ കോൾ ബുക്കിംഗ്\nഓൺലൈൻ ആക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഫോണിൽ വിളിച്ച് ബുക്കിംഗ് എടുക്കുന്ന ബുദ്ധിമുട്ട് ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം? ഓൺലൈൻ ബുക്കിംഗ് എങ്ങനെ സഹായകരമാകുന്നു?',
 cap_en='How to avoid the hassle of taking bookings over the phone? See how online booking helps.',
 cap_mg='Phonil vilichu booking edukkunna prashnam ozhivakkan enthu cheyyam? Online booking engane sahayamakum?')

