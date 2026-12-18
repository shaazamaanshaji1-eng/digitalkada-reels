# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd090', 'nri_business', 'B', 'gulfoffice', 'ഐഫോൺ ആപ്പിന് എന്തൊക്കെ കാര്യങ്ങൾ വേണം?', [('A', 'wide', 'ആസിഫേ, ഐഫോൺ ആപ്പ് ചെയ്യുമ്പോൾ എന്തെങ്കിലും വ്യത്യാസമുണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, ഉണ്ട്, ആപ്പിൾ ആപ്പ് സ്റ്റോറിനായി വാർഷിക മെമ്പർഷിപ്പ് വേണം.'), ('A', 'A', 'ആൻഡ്രോയിഡിൽ നിന്നും ഇത് മാറിയാണോ?'), ('V', 'wide', 'അതെ, ആപ്പിളിന്റെ ഡെവലപ്പർ മെമ്പർഷിപ്പ് വേർഷൻ വാർഷികമാണ്.'), ('V', 'V', 'രണ്ട് സ്റ്റോറുകളും ആപ്പ് വിശദമായി പരിശോധിച്ച ശേഷമേ അംഗീകരിക്കൂ.'), ('A', 'wide', 'വിവരങ്ങൾ വളരെ ഉപകാരപ്രദമായി.')],
 'ഐഫോൺ ആപ്പിനായി\nവാർഷിക മെമ്പർഷിപ്പ് വേണം', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഐഫോൺ ആപ്പ് നിർമ്മിക്കുമ്പോൾ ആപ്പിൾ സ്റ്റോർ ആവശ്യകതകൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? വാർഷിക മെമ്പർഷിപ്പിനെക്കുറിച്ച് അറിയുക.',
 cap_en='What do you need to know about iPhone app development? Learn about annual developer memberships.',
 cap_mg='iPhone app cheyyubol enthokke shradhikkണം? Annual Apple developer membership ariyuka.')
