# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd055', 'delivery_business', 'B', 'shop', 'ആപ്പ് ചെയ്യും മുമ്പ് 5 ചോദ്യങ്ങൾ', [('A', 'wide', 'സുരേഷേ, ആപ്പ് വേണമെന്ന് തീരുമാനിക്കും മുൻപ് ചില കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'ബിനൂ, എന്തൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('A', 'A', 'കസ്റ്റമർക്ക് ആപ്പ് തന്നെ വേണോ എന്ന് ആദ്യം ചോദിക്കുക.'), ('V', 'wide', 'ആവശ്യങ്ങൾ തിരിച്ചറിഞ്ഞ് മാത്രം തുടരുക.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ\nവ്യക്തത നേടൂ.', topics.CTAS['app'][0], theme='new',
 cap_ml='ആപ്പ് ചെയ്യുന്നതിന് മുൻപ് ചോദിക്കേണ്ട ചോദ്യങ്ങൾ എന്തൊക്കെയാണ്? കേരളത്തിലെ സംരംഭകർക്കായി. ഇത് ആർക്കാണ് ആവശ്യമുളളത് എന്ന് അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Questions to ask before making an app for businesses in Kerala. Send this to your business partner.',
 cap_mg='App cheyyunnathinu munpu chodikkenda 5 chodyangal. Keralathile business-ukalkkayi. Ee video oru business partner-inu ayach kodukkoo.')
