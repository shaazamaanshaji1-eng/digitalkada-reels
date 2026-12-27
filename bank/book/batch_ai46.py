# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd197', 'clinic', 'A', 'office', 'നോ-ഷോ കുറക്കാനും റിമൈൻഡർ', [('A', 'wide', 'രാഹുലേ, ബുക്ക് ചെയ്തിട്ട് വരാത്തവരെ എങ്ങനെ നിയന്ത്രിക്കും?'), ('V', 'V', 'നേഹേ, ഓട്ടോമാറ്റിക് റിമൈൻഡറുകൾ അയക്കുന്നത് നല്ലൊരു വഴിയാണ്.'), ('A', 'A', 'അത് ആളുകൾക്ക് എങ്ങനെ ലഭിക്കും?'), ('V', 'wide', 'അപ്പോയിന്റ്മെന്റ് സമയത്തിന് മുൻപ് മെസ്സേജ് എത്തും.'), ('V', 'V', 'ഇതുവഴി അവസാന നിമിഷം മുടങ്ങുന്നത് വലിയ രീതിയിൽ കുറയ്ക്കാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഈ സൗകര്യം ചേർക്കാം.')],
 'റിമൈൻഡർ അയച്ചു നോക്കൂ\nസമയ നഷ്ടം ഒഴിവാക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='ക്ലിനിക്കുകളിലും സലൂണുകളിലും നോ-ഷോ അതായത് വരാതിരിക്കുന്നവരെ എങ്ങനെ കുറയ്ക്കാം? റിമൈൻഡറുകൾ നൽകി ഇത് പരിഹരിക്കാം. ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to reduce no-shows in clinics and salons? Solve this by sending reminders. Send this to your friends.',
 cap_mg='Clinics-ilum salon-ilum no-shows engane reduce cheyyam? Reminders nalki ith solve cheyyam. Ith friends-nu ayachu kodukku.')
