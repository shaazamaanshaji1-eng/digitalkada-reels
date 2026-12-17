# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd161', 'spices_export', 'A', 'office', 'ഓൺലൈൻ ഷോപ്പിന് ഡിസൈൻ മാത്രം പോരേ?', [('A', 'wide', 'രാഹുലേ, നല്ല പ്രോഡക്ട് ഫോട്ടോകളും ലേഔട്ടും മാത്രം ഉണ്ടായാൽ ഓൺലൈൻ ഷോപ്പ് വിജയകരമാകുമോ?'), ('V', 'V', 'നേഹേ, പോരാ, പേയ്മെന്റ്, ഡെലിവറി, സ്റ്റോക്ക് വിവരങ്ങൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'ദിവസവും ഉള്ള സ്റ്റോക്ക് വിവരങ്ങൾ എങ്ങനെ നോക്കും?'), ('V', 'wide', 'ഓരോ ഓർഡർ വരുമ്പോഴും സ്റ്റോക്ക് തനിയെ കുറയുന്ന ഓട്ടോമേഷൻ സിസ്റ്റം വെക്കാം.'), ('V', 'V', 'ആളുകൾക്ക് സാധനം കൃത്യമായി എത്തിക്കാൻ നല്ലൊരു റിട്ടേൺ പോളിസിയും വേണം.'), ('A', 'wide', 'വെബ്സൈറ്റിന്റെ കാര്യങ്ങൾ എല്ലാം ശരിയായി പ്ലാൻ ചെയ്യാം.')],
 'ഡിസൈൻ മാത്രമല്ല\nകൃത്യമായ സിസ്റ്റം', topics.CTAS['shop'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ഭംഗിയാക്കുന്നത് പോലെ പ്രധാനമാണ് അതിലെ ഓർഡർ മാനേജ്മെന്റും സ്റ്റോക്ക് അപ്ഡേറ്റുകളും. വ്യക്തമായ പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ ബിസിനസ് സുഗമമായി നടക്കും. നിങ്ങൾക്ക് എന്താണ് അഭിപ്രായം?',
 cap_en='Managing orders and updating stocks is as important as web design. With proper planning, your online business runs smoothly. What is your opinion?',
 cap_mg='Website bhangiyaakkunnath pole pradhaanamaghaan athile order managementum stock updatukalum. Vyakthamaaya planning undenkil business sugamaayi nadakkum. Ningalkk enthaanu abhipraayam?')
