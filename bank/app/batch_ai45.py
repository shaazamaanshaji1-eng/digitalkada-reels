# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd212', 'startup_founder', 'B', 'cafe', 'ആപ്പ് ചെയ്യും മുൻപ് അറിയാൻ', [('A', 'wide', 'റോഷാ, പുതിയ ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് എന്തൊക്കെ കാര്യങ്ങൾ ചോദിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം കസ്റ്റമറിന് ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യേണ്ട ആവശ്യമുണ്ടോ എന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'സാങ്കേതികമായി എന്താണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ഐഫോണും ആൻഡ്രോയിഡും ഒരുപോലെ വേണോ എന്ന് തീരുമാനിക്കണം.'), ('V', 'V', 'കൂടാതെ ഭാവിയിൽ വരാവുന്ന അപ്ഡേറ്റുകൾ എങ്ങനെ ചെയ്യുമെന്നും ചോദിക്കണം.'), ('A', 'wide', 'ഇ കാര്യങ്ങൾ ആദ്യം തന്നെ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'കൃത്യമായ ചോദ്യങ്ങൾ\nനല്ല ആപ്പ് പ്ലാൻ', topics.CTAS['app'][0], theme='faq',
 cap_ml='മൊബൈൽ ആപ്പ് നിർമ്മാണം തുടങ്ങുന്നതിന് മുൻപ് ചില പ്രധാന ചോദ്യങ്ങൾ ചോദിക്കേണ്ടതുണ്ട്. കസ്റ്റമർ ആവശ്യവും ഫോൺ പ്ലാറ്റ്ഫോമുകളും മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് നല്ലതാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Ask key questions before starting mobile app development. Understand platform requirements and maintenance needs early. Comment to learn more.',
 cap_mg='App thudangum munpu ee karyangal chodikkoo. Customer aavashyavum phone platformukalum munkootti manassilaakkuka. Kooduthal vivarangalkku comment cheyyoo.')
