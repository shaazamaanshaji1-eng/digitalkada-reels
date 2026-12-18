# uiux: written by a free AI (openrouter / google/gemma-4-26b-a4b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd151', 'nri_business', 'B', 'gulfoffice', 'ഡിസൈൻ മാറ്റാൻ ഇത്ര ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'ആസിഫേ, ആപ്പ് നിർമ്മിച്ച ശേഷം ഡിസൈൻ മാറ്റാൻ വലിയ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'ഷഹാനേ, അതെ, കോഡിംഗ് കഴിഞ്ഞാൽ മാറ്റം വരുത്താൻ പ്രയാസമാണ്.'), ('A', 'A', 'അപ്പോൾ എങ്ങനെ ഒഴിവാക്കാം?'), ('V', 'wide', 'കോഡിംഗിന് മുൻപ് ഡിസൈൻ പ്രോട്ടോടൈപ്പിലൂടെ ഉറപ്പിക്കാം.'), ('V', 'V', 'അത് വഴി മാറ്റങ്ങൾ വരുത്തുന്നത് വളരെ എളുപ്പമാണ്.'), ('A', 'wide', 'അപ്പോൾ ആദ്യം ഡിസൈൻ പ്ലാൻ ചെയ്യണം അല്ലേ?')],
 'ആദ്യം ഡിസൈൻ\nപിന്നെ കോഡിംഗ്', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പ് നിർമ്മാണത്തിൽ ഡിസൈൻ മാറ്റങ്ങൾ വരുത്തുന്നത് എളുപ്പമാക്കാൻ എന്ത് ചെയ്യണം? കോഡിംഗിന് മുൻപ് പ്രോട്ടോടൈപ്പ് തയ്യാറാക്കുന്നത് നല്ലതാണ്.',
 cap_en='How to make design changes easier in app building? Preparing a prototype before coding is a good idea.',
 cap_mg='App nirmanamathil design mattangal varuthunnath eluppamakkan enthu cheyanam? Codinginu munpu prototype thayyarakkunnath nallathannu.')
