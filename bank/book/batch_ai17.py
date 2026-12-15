# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd083', 'salon', 'A', 'shop', 'സലൂണിൽ കസ്റ്റമർ വരാത്ത\nനഷ്ടം എങ്ങനെ ഒഴിവാക്കാം?', [('A', 'wide', 'സുരേഷേ, ബുക്കിംഗ് എടുത്തിട്ട് കസ്റ്റമർ വരാതിരുന്നാൽ ആ സമയം വെറുതെ പോകില്ലേ?'), ('V', 'V', 'ബിനൂ, അതിനാണ് നോ ഷോ കുറയ്ക്കാൻ ഓട്ടോമാറ്റിക് റിമൈൻഡറുകൾ അയക്കുന്നത്.'), ('A', 'A', 'റിമൈൻഡർ പോയാൽ അവർ വരുമോ?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്തിന് മുൻപ് മെസ്സേജ് പോകുമ്പോൾ അവർ വരാനോ സമയം മാറ്റാനോ ശ്രദ്ധിക്കും.'), ('V', 'V', 'മുൻകൂട്ടി പണമെടുക്കുന്ന രീതിയും ഇതിൽ സെറ്റ് ചെയ്യാൻ സാധിക്കും.'), ('A', 'wide', 'അത് നല്ലതാണ്, നഷ്ടം കുറക്കാൻ സഹായിക്കും.')],
 'റിമൈൻഡർ നൽകി\nനഷ്ടം കുറക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂണുകളിൽ കസ്റ്റമർ ബുക്കിംഗ് എടുത്തിട്ട് വരാതിരിക്കുന്നത് വലിയ നഷ്ടമാണ്. ഇത് ഒഴിവാക്കാൻ റിമൈൻഡർ സിസ്റ്റം സഹായിക്കും. ഈ വീഡിയോ ഉപകാരപ്പെടുമെങ്കിൽ ഷെയർ ചെയ്യൂ.',
 cap_en="Reduce no-shows in your salon with automatic reminders. Ensure your staff's time is utilized properly. Share this video if you find it helpful.",
 cap_mg='Salon-il booking eduthittu varathirunnallulla nashtam ozhivakkan reminder system sahayikkum. Ithu useful anennu thonniyal share cheyyoo.')

duo('bkd085', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേയിൽ ഡബിൾ ബുക്കിംഗ്\nഎങ്ങനെ ഒഴിവാക്കാം?', [('A', 'wide', 'ജെയ്സൺ, ഒരേ മുറി തന്നെ രണ്ടുപേർക്ക് ബുക്ക് ആയി പോകുന്നത് വലിയ തലവേദനയാണ്.'), ('V', 'V', 'നീതൂ, എല്ലാ ബുക്കിംഗുകളും ഒരു കലണ്ടറിൽ സിങ്ക് ചെയ്താൽ ഈ പ്രശ്നം വരില്ല.'), ('A', 'A', 'അത് എങ്ങനെയാണ് നടക്കുന്നത്?'), ('V', 'wide', 'ഒരാൾ ഒരു റൂം ബുക്ക് ചെയ്താൽ ആ തീയതി മറ്റുള്ളവർക്ക് കാണാൻ കഴിയില്ല.'), ('V', 'V', 'ബുക്കിംഗ് ഹിസ്റ്ററി നോക്കി കസ്റ്റമർക്ക് ബില്ലും റിമൈൻഡറും അയക്കാം.'), ('A', 'wide', 'ഇത് വലിയ ആശ്വാസമാകുമല്ലോ.')],
 'ഡബിൾ ബുക്കിംഗ്\nഇനി പേടിക്കണ്ട', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഹോംസ്റ്റേകളിൽ ഒരേ മുറി രണ്ടുപേർക്ക് ബുക്ക് ആകുന്നത് തടയാൻ സെൻട്രലൈസ്ഡ് ബുക്കിംഗ് സിസ്റ്റം ആവശ്യമാണ്. ഈ അറിവ് സുഹൃത്തുക്കൾക്കും പങ്കുവെക്കൂ.',
 cap_en='Avoid double booking in your homestay. Sync all reservations in one calendar for smooth operations. Share this information with your friends.',
 cap_mg='Homestay-il double booking ozhivakkan centralized booking system sahayikkum. Ithu ellam oru calendar-il manage cheyyam. Share this video.')
