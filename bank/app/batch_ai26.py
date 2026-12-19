# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd122', 'delivery_business', 'A', 'teashop', 'ഐഫോൺ ആപ്പ് ഉണ്ടാക്കാൻ എന്ത് വേണം?', [('A', 'wide', 'വിഷ്ണൂ, ഐഫോണിൽ ആപ്പ് ഇടാൻ സാധാരണ ആൻഡ്രോയിഡിനേക്കാൾ വ്യത്യാസമുണ്ടോ?'), ('V', 'V', 'അനൂ, ഉണ്ട്, ആപ്പിൾ സ്റ്റോറിനായി പ്രത്യേക ഡെവലപ്പർ അംഗത്വം വേണം.'), ('A', 'A', 'അതിന് വേറെ എന്തെങ്കിലും പരിശോധനകൾ ഉണ്ടോ?'), ('V', 'wide', 'രണ്ട് സ്റ്റോറുകളും അവരുടേതായ നിബന്ധനകൾ പരിശോധിച്ചേ ആപ്പ് എടുക്കൂ.'), ('V', 'V', 'ആപ്പിന്റെ ഫീച്ചറുകൾ അനുസരിച്ച് മെയിന്റനൻസ് ചെലവും മാറും.'), ('A', 'wide', 'ഇത് മുൻകൂട്ടി പ്ലാൻ ചെയ്യേണ്ടതാണ് അല്ലേ?')],
 'ഐഫോൺ ആപ്പ് നിർമ്മാണത്തിൽ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', topics.CTAS['app'][0], theme='new',
 cap_ml='ഐഫോൺ ആപ്പ് പ്ലേ സ്റ്റോറിൽ നിന്നും ഐഫോൺ ആപ്പ് സ്റ്റോറിൽ നിന്നും എങ്ങനെ വ്യത്യാസപ്പെട്ടിരിക്കുന്നു?',
 cap_en='What are the key differences when building and publishing an iPhone app for your business?',
 cap_mg='iPhone app undaakkaan enthokke venam? App cheyyum munpu ariyendath.')

