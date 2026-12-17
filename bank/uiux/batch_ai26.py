# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd122', 'startup_founder', 'A', 'teashop', 'ഡിസൈൻ ടൈംലൈൻ മാറുന്നത് എന്തുകൊണ്ട്?', [('A', 'wide', 'വിഷ്ണൂ, ഡിസൈൻ തീരാൻ എടുക്കുന്ന സമയം എന്തുകൊണ്ട് മാറുന്നു?'), ('V', 'V', 'അനൂ, ഓരോ പ്രൊജക്റ്റിലെയും ഫീച്ചറുകൾ അനുസരിച്ച് സമയം മാറും.'), ('A', 'A', 'എന്തൊക്കെയാണ് സമയം തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'സ്ക്രീനുകളുടെ എണ്ണവും ആവശ്യമായ ഫീച്ചറുകളും ആണ് സമയം തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ആദ്യം തന്നെ കൃത്യമായ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഇത് പ്രൊജക്റ്റ് കൃത്യസമയത്ത് തീർക്കാൻ സഹായിക്കും.')],
 'ഫീച്ചറുകൾ മാറുമ്പോൾ\nസമയവും മാറും', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ഡിസൈൻ ടൈംലൈൻ എന്തുകൊണ്ട് മാറുന്നു? പ്രൊജക്റ്റിലെ ഫീച്ചറുകൾ എങ്ങനെ സമയത്തെ ബാധിക്കുന്നു എന്ന് അറിയാം.',
 cap_en='Why does design timeline change? Know how features affect the schedule.',
 cap_mg='Design timeline enthുകൊണ്ട് maarunnu? Projectile featurekal engane samayathhe baadikkunnu ennu ariyaam.')

