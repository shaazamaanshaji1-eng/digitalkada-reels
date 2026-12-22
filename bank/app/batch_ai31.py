# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd144', 'nri_business', 'B', 'gulfoffice', 'ആപ്പ് ചെലവ് തീരുമാനിക്കുന്ന കാര്യങ്ങൾ', [('A', 'wide', 'ആസിഫേ, ഒരു മൊബൈൽ ആപ്പിന്റെ ചെലവ് എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('V', 'V', 'ഷഹാനേ, പേജുകളുടെ എണ്ണവും സവിശേഷതകളും അനുസരിച്ച് ചെലവ് മാറും.'), ('A', 'A', 'സമയം എത്ര എടുക്കും?'), ('V', 'wide', 'ഓരോ പ്രൊജക്റ്റിന്റെയും ഘടന അനുസരിച്ച് സമയവും മാറും.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് ചെലവുകളും മുൻകൂട്ടി ചോദിച്ചറിയുക.'), ('A', 'wide', 'ഇനി പ്രൊജക്റ്റ് തുടങ്ങും മുൻപ് ഇത് ചോദിക്കാം.')],
 'ആപ്പ് ചെലവും സമയവും\nതീരുമാനിക്കുന്നത് എങ്ങനെ', topics.CTAS['app'][0], theme='crm',
 cap_ml='മൊബൈൽ ആപ്പ് നിർമ്മാണ ചെലവ് എന്തിനെയൊക്കെ ആശ്രയിച്ചിരിക്കുന്നു? ബിസിനസ് സംരംഭകർ ഇത് അറിയുക. നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='What decides the cost and timeline of a business app? Know what factors matter before you start. Send this to your brother starting a shop in the Gulf.',
 cap_mg='App chelavu theerumanikkunna karyangal. Ithu ariyuka. Send this to your brother starting a shop in the Gulf.')

