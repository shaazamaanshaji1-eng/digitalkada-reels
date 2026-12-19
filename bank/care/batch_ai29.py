# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd129', 'email_problem', 'A', 'teashop', 'ബിസിനസ് ഇമെയിൽ ഉപയോഗിക്കാത്തത് কেন?', [('A', 'wide', 'വിഷ്ണൂ, സാധാരണ മെയിൽ പോരെ ബിസിനസിന്?'), ('V', 'V', 'അനൂ, അത് പ്രൊഫഷണൽ ആയി തോന്നില്ല.'), ('A', 'A', 'എന്താണ് വലിയ വ്യത്യാസം?'), ('V', 'wide', 'പേരിൽ തന്നെ ബിസിനസ് വരുന്നത് വിശ്വാസ്യത കൂട്ടും.'), ('V', 'V', 'ആളുകൾക്ക് നിങ്ങളെ പെട്ടെന്ന് തിരിച്ചറിയാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ ബിസിനസ് മെയിൽ തുടങ്ങാം.')],
 'പ്രൊഫഷണൽ ലുക്കിന്\nബിസിനസ് മെയിൽ വേണം', topics.CTAS['care'][0], theme='crm',
 cap_ml='ബിസിനസ് ഇമെയിൽ എന്തിനാണ്? ഓൺലൈൻ ബിസിനസ് നടത്തുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why use a business email? Send this to your online business friend.',
 cap_mg='Business email enthinu? Online business cheyyunna kootukarkk ayach kodukku.')
