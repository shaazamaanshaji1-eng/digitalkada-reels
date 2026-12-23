# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd156', 'clinic', 'B', 'office', 'ക്ലിനിക്കിൽ നോ-ഷോ കുറക്കാൻ\nറിമൈൻഡർ എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിൽ ബുക്ക് ചെയ്തിട്ട് വരാത്തവരെ എങ്ങനെ കുറയ്ക്കും?'), ('V', 'V', 'നേഹേ, ഓട്ടോമാറ്റിക് റിമൈൻഡർ വഴി ഇത് പരിഹരിക്കാം.'), ('A', 'A', 'അത് രോഗികൾക്ക് എങ്ങനെ ലഭിക്കും?'), ('V', 'wide', 'കൃത്യ സമയത്ത് കൺഫർമേഷനും ഓർമ്മപ്പെടുത്തലും പോകും.'), ('V', 'V', 'ഇതുവഴി അവസാന നിമിഷത്തെ മാറ്റങ്ങൾ ഒഴിവാക്കാം.'), ('A', 'wide', 'ഈ ഫീച്ചർ വളരെ ഉപകാരപ്പെടും.')],
 'റിമൈൻഡറുകൾ വഴി\nബുക്കിംഗ് കൃത്യമാക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ക്ലിനിക്കിൽ നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ എങ്ങനെ സഹായിക്കും? പുതിയ സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How reminders reduce no-shows in clinics. Send this to your friend starting a new business.',
 cap_mg='Clinictil no-show kurakkan reminder engane sahayamennu ariyuka. Puthiya sambhambham thudangunna yudhrhuthinu idhu ayachu kodukku.')

