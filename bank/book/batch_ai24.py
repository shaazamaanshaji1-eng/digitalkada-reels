# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd107', 'tuition', 'A', 'classroom', 'നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ വഴി സാധിക്കുമോ?', [('A', 'wide', 'ആദർശേ, സലൂണിൽ ആളുകൾ വരാത്തത് എങ്ങനെ കുറയ്ക്കാം?'), ('V', 'V', 'നിമ്മീ, കൃത്യമായ റിമൈൻഡർ നൽകി നോ-ഷോ ഒഴിവാക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് അയക്കുന്നത്?'), ('V', 'wide', 'ബുക്കിംഗ് കൺഫോം ആകുമ്പോൾ തന്നെ മെസ്സേജ് പോകും.'), ('V', 'V', 'ഇത് വഴി കസ്റ്റമർ സമയം തെറ്റിക്കാതെ എത്തും.'), ('A', 'wide', 'ഇത് വലിയൊരു ആശ്വാസമാണ്.')],
 'റിമൈൻഡർ നൽകാം\nനോ-ഷോ കുറയ്ക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂണിൽ ആളുകൾ വരാത്തത് എങ്ങനെ കുറയ്ക്കാം? കൃത്യമായ റിമൈൻഡർ നൽകി നോ-ഷോ ഒഴിവാക്കാം. ഇത് വഴി കസ്റ്റമർ സമയം തെറ്റിക്കാതെ എത്തും.',
 cap_en='How to reduce people not showing up at the salon? Avoid no-shows by giving proper reminders. This way customers arrive on time.',
 cap_mg='Salon-il alukal varathathu engane kurakkan? Kruthyaya reminder nalki no-show ozhivakkam. Ithu vazhi customer samayam thettikathe ethum.')
