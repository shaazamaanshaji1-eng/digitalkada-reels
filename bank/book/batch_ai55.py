# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd245', 'salon', 'B', 'shop', 'സലൂണിൽ നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ കൊടുക്കൂ', [('A', 'wide', 'സുരേഷേ, ബുക്ക് ചെയ്ത ശേഷം കസ്റ്റമർ വരാതിരുന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ബിനൂ, അതിന് ഓട്ടോമാറ്റിക് റിമൈൻഡർ മെസ്സേജ് അയക്കാം.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് നോ-ഷോ കുറയ്ക്കുന്നത്?'), ('V', 'wide', 'സമയം ആകുമ്പോൾ ഫോണിൽ ഓർമ്മപ്പെടുത്തൽ എത്തും.'), ('V', 'V', 'അതുവഴി മറന്നുപോകുന്ന സാഹചര്യം ഒഴിവാക്കാം.'), ('A', 'A', 'കസ്റ്റമർക്ക് ഇത് ഉപയോഗിക്കാൻ എളുപ്പമാണോ?'), ('V', 'wide', 'തീർച്ചയായും, ലിങ്ക് വഴി അവർക്ക് ബുക്കിംഗ് മാറ്റാനും പറ്റും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ സലൂണിൽ സെറ്റ് ചെയ്യാം.')],
 'നോ-ഷോ കുറയ്ക്കാൻ\nറിമൈൻഡർ നൽകാം', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂണുകളിൽ ബുക്ക് ചെയ്തിട്ട് വരാത്തവരെ ഒഴിവാക്കാൻ റിമൈൻഡർ എങ്ങനെ സഹായിക്കും. പുതിയ സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How reminders help reduce no-shows in salons. Send this to a friend starting a new salon.',
 cap_mg='Salon-il no-show kurakkaan reminder engane sahayıkkum. Puthiya salon thudangunna frind-nu ithu ayachu kodukku.')

