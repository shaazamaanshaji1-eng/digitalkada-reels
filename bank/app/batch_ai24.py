# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd111', 'startup_founder', 'B', 'office', 'ആപ്പ് ചെയ്യാൻ എന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് നിർമ്മിക്കാൻ കൊടുക്കുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം?'), ('V', 'V', 'നേഹേ, ആപ്പിന്റെ ഫീച്ചറുകൾ, സ്ക്രീനുകൾ, പിന്നെ ഹോസ്റ്റിംഗ് ചെലവുകൾ എന്നിവ ചോദിക്കുക.'), ('A', 'A', 'അതൊക്കെ ഓരോ പ്രൊജക്റ്റിനും മാറില്ലേ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോരുത്തരുടെയും ആവശ്യങ്ങൾക്ക് അനുസരിച്ച് ഇവ മാറും.'), ('V', 'V', 'ആദ്യം തന്നെ ഇതെല്ലാം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഞാൻ അത് ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ആദ്യം തന്നെ എല്ലാ\nകാര്യങ്ങളും ചോദിച്ചറിയുക', topics.CTAS['app'][0], theme='faq',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഫീച്ചറുകളും ചെലവുകളും എങ്ങനെയാണ് തീരുമാനിക്കുന്നത് എന്ന് ചോദിച്ചറിയുക. ഈ വിവരം പ്രയോജനപ്രദമായി തോന്നുയോ?',
 cap_en='Ask about features, screens, and maintenance costs before starting your app project.',
 cap_mg='App cheyyum munpu featuresum chelavukalum engane aanu manassilakkendathu ennu chodiykuka.')

