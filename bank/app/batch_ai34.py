# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd163', 'institute', 'B', 'teashop', 'ആപ്പ് വേണോ എന്ന് ചോദിക്കും മുൻപ്', [('A', 'wide', 'വിഷ്ണൂ, സ്ഥാപനത്തിന് ആപ്പ് വേ겠മെന്ന് തീരുമാനിക്കും മുൻപ് എന്ത് ചെയ്യണം?'), ('V', 'V', 'അനൂ, ആദ്യം കസ്റ്റമേഴ്സിന് ആപ്പ് കൊണ്ട് യഥാർത്ഥ പ്രയോജനം ഉണ്ടോ എന്ന് നോക്കൂ.'), ('A', 'A', 'എല്ലാവരും ആപ്പ് ചോദിക്കുന്നുണ്ടല്ലോ.'), ('V', 'wide', 'മറ്റുള്ളവർ ചെയ്യുന്നു എന്ന് കരുതി നമ്മളും ചെയ്യരുത്.'), ('V', 'V', 'വെബ്സൈറ്റോ പിഡബ്ല്യുഎയോ ആ ലക്ഷ്യം നേടാൻ കഴിഞ്ഞേക്കാം.'), ('A', 'wide', 'ഞാൻ കൂട്ടുകാരനായ രാഹുലിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കാം.')],
 'ആപ്പ് ആവശ്യമുണ്ടോ എന്ന്\nസുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='ബിസിനസിന് ആപ്പ് വേണമെന്ന് തീരുമാനിക്കും മുൻപ് ഈ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who is planning to build a mobile app for their business.',
 cap_mg='Bisinesinu app venamennu thirumanikkum munpu ee suhruthinu ee video ayachu kodukku.')

