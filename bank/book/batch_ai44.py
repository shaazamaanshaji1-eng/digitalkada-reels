# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd185', 'salon', 'A', 'shop', 'സലൂണിൽ നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ നൽകണോ?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് വരാത്തവരെ എങ്ങനെ കുറയ്ക്കും?'), ('V', 'V', 'ബിനൂ, ഓട്ടോമാറ്റിക് റിമൈൻഡർ മെസ്സേജ് വഴി ഇത് കുറയ്ക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?'), ('V', 'wide', 'അപ്പോയിന്റ്മെന്റ് സമയത്തിന് മുൻപ് കസ്റ്റമർക്ക് നോട്ടിഫിക്കേഷൻ പോകും.'), ('V', 'V', 'ഇതുവഴി ടൈം സ്ലോട്ട് വേസ്റ്റ് ആകുന്നത് ഒഴിവാക്കാം.'), ('A', 'wide', 'ഇത് നല്ലൊരു സൗകര്യം തന്നെയാണല്ലോ.')],
 'നോ-ഷോ കുറയ്ക്കാം\nകൃത്യസമയത്ത് സേവനം നൽകാം', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂണുകളിൽ ബുക്ക് ചെയ്തിട്ട് വരാത്തവരെ കുറക്കാൻ റിമൈൻഡർ മെസ്സേജുകൾ എങ്ങനെ സഹായിക്കും? ഈ രീതി ട്രൈ ചെയ്തു നോക്കൂ.',
 cap_en='How reminder messages help reduce no-shows in salons. Try this method out.',
 cap_mg='Salons-il book cheythittu varathavare kurakkan reminder messages engane sahayikkum? Ee reethi try cheythu nookku.')
