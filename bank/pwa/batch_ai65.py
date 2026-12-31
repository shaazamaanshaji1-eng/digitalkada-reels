# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwt269', 'small_shop', 'A', 'teashop', '3 കാര്യം: വെബ് ആപ്പ് ചെയ്യുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ഒരു ഓൺലൈൻ ഷോപ്പിൽ പ്രോഗ്രസ്സീവ് വെബ് ആപ്പ് ചെയ്യുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'അനൂ, ആദ്യം ഇത് പ്രധാനമായും മൂന്ന് കാര്യങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു എന്ന് മനസ്സിലാക്കുക.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്: ആവശ്യമായ ഫീച്ചറുകൾ, രണ്ട്: ഒട്ടനവധി ഫോണുകളിലെ ടെസ്റ്റിംഗ്, മൂന്ന്: ഹോസ്റ്റിംഗ്.'), ('V', 'V', 'ഇവയാണ് ഇതിന്റെ ചിലവും സമയവും പ്രധാനമായും തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ഇത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുന്നത് നന്നായിരിക്കും.')],
 'ഫീച്ചറുകളും ടെസ്റ്റിംഗും നോക്കി\nകൃത്യമായി പ്ലാൻ ചെയ്യുക.', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='വെബ് ആപ്പ് നിർമ്മിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ബിസിനസ്സ് ഉടമകൾ ഇത് അറിഞ്ഞിരിക്കുക. ഈ അറിവ് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും അയച്ചു കൊടുക്കൂ.',
 cap_en='3 important things to know when building a web app. Business owners know this. Send this knowledge to your friends too.',
 cap_mg='Web app nirmikkumbol arinjirikkenda 3 pradhana karyangal. Business udamakal ithu arinjirikkuka. Ee arivu ningalude suhruthukalkkum ayachu kodukku.')
