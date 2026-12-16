# uiux: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd108', 'product_team', 'A', 'classroom', 'ഡിസൈൻ മാറ്റാൻ\nഎന്താണ് ഇത്ര താമസം?', [('A', 'wide', 'ആദർശേ, ആപ്പിലെ ഒരു ബട്ടന്റെ സ്ഥാനം മാറ്റാൻ ഇത്രയും സമയം വേണ്ടതുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ഒരു മാറ്റം വരുത്തുമ്പോൾ അത് മൊത്തം ആപ്പിന്റെ പ്രവർത്തനത്തെ ബാധിക്കും.'), ('A', 'A', 'അത് വെറുമൊരു ഡിസൈൻ മാറ്റം മാത്രമല്ലേ?'), ('V', 'wide', 'അല്ല, ആ ബട്ടൺ മാറ്റുന്നത് യൂസർ എങ്ങനെ ആപ്പ് ഉപയോഗിക്കുന്നു എന്നതിനെ മാറ്റും.'), ('V', 'V', 'ഓരോ പ്രോജക്റ്റിലും ഫീച്ചറുകൾ അനുസരിച്ചാണ് ഇതിന്റെ സമയം തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായി പ്ലാൻ ചെയ്ത് മാറ്റങ്ങൾ വരുത്തുന്നതാണ് ബുദ്ധി.')],
 'ഓരോ മാറ്റവും\nകൃത്യമായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ആപ്പ് ഡിസൈനിൽ വരുത്തുന്ന ചെറിയ മാറ്റങ്ങൾ പോലും വലിയ സ്വാധീനം ചെലുത്തും. എന്തുകൊണ്ടാണ് ഇത്തരം മാറ്റങ്ങൾക്ക് കൃത്യമായ പ്ലാനിംഗ് വേണ്ടതെന്ന് നോക്കാം.',
 cap_en='Even small design changes in an app can impact user experience. Understand why careful planning is needed for every update. Check this out.',
 cap_mg='App designil varuthunna cheriya maattangal polum valiya swadheenam cheluthum. Enthukondanu itharam mattangalkku krithyamaya planning vendathennu nokkam.')
