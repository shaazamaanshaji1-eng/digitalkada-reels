# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act108', 'creator_business', 'A', 'home', '3 കാര്യം: എഐ കണ്ടന്റ് ഉപയോഗം', [('A', 'wide', 'അരുണേ, ബിസിനസ് പേജിനായി എഐ ഉപയോഗിക്കുമ്പോൾ അറിയേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ആദ്യത്തെ കാര്യം: ക്യാപ്ഷനും ഐഡിയയും എഐ വഴി തയ്യാറാക്കാം.'), ('V', 'V', 'രണ്ടാമത്തെ കാര്യം: പോസ്റ്റുകൾ മുൻകൂട്ടി ഷെഡ്യൂൾ ചെയ്യാം.'), ('V', 'wide', 'മൂന്നാമത്തെ കാര്യം: ഫൈനൽ പോസ്റ്റ് മനുഷ്യർ തന്നെ പരിശോധിക്കണം.'), ('A', 'A', 'ഇത് ചെയ്യാൻ എന്തൊക്കെ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം?'), ('V', 'V', 'നിങ്ങളുടെ ആവശ്യത്തിനനുസരിച്ച് ഫീച്ചറുകളും സമയവും മാറും.'), ('A', 'wide', 'ഇപ്പോൾ കാര്യങ്ങൾ വ്യക്തമായി മനസ്സിലായി.')],
 'മൂന്ന് കാര്യങ്ങൾ\nശ്രദ്ധിച്ച് ചെയ്യുക', topics.CTAS['aic'][0], theme='tip',
 cap_ml='ബിസിനസ് പേജിൽ എഐ കണ്ടന്റ് ഉപയോഗിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='Three important things to know when using AI content for your business page automation and scheduling.',
 cap_mg='Business page-il AI content use cheyyumpol arinjirikkanam moonu pradhaana karyangal enthaanennu ariyaamo?')

