# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd109', 'salon', 'B', 'shop', 'സലൂണിൽ നോ-ഷോ കുറയ്ക്കാൻ എന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് ആളുകൾ വരാത്തത് പ്രശ്നമാണോ?'), ('V', 'V', 'ബിനൂ, അതിന് റിമൈൻഡർ മെസ്സേജ് അയക്കുന്നത് നല്ലതാണ്.'), ('A', 'A', 'അതുവഴി ആളുകൾ വരാതിരിക്കുന്നത് കുറയുമോ?'), ('V', 'wide', 'കസ്റ്റമേഴ്സിന് കൃത്യമായ സമയ വിവരം ഓർമ്മിപ്പിക്കാൻ സാധിക്കും.'), ('V', 'V', 'സ്റ്റാഫ് കലണ്ടറും സ്ലോട്ട് ലെങ്തും ഇതിൽ പ്രധാനമാണ്.'), ('A', 'wide', 'ഇത് നോ-ഷോ കുറയ്ക്കാൻ സഹായിക്കുമല്ലോ.')],
 'റിമൈൻഡർ നൽകാം\nനഷ്ടം ഒഴിവാക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂണിൽ ബുക്ക് ചെയ്തിട്ട് ആളുകൾ വരാത്ത നോ-ഷോ പ്രശ്നം എങ്ങനെ കുറയ്ക്കാം? റിമൈൻഡർ സിസ്റ്റം എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ. നിങ്ങളുടെ സലൂണിൽ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en="How to reduce no-shows in your salon when people book but don't show up? See how a reminder system helps. Have you tried this in your salon?",
 cap_mg='Salon-il book cheythittu alukal varatha no-show preshnam engane kurakkam? Reminder system engane sahayamakkunnu ennu nokku.')
