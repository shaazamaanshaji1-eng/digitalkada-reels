# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt253', 'home_baker', 'A', 'home', '3 കാര്യം: പുതിയ ഓൺലൈൻ കടയ്ക്ക്', [('A', 'wide', 'അരുണേ, ഹോം കേക്ക് ബിസിനസിന് പുതിയ വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, പ്രധാനമായും മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി മുൻകൂട്ടി തിരുമാനിക്കണം.'), ('A', 'A', 'ആദ്യമായി ചെയ്യേണ്ടത് എന്താണ്?'), ('V', 'wide', 'നല്ല പ്രൊഡക്റ്റ് ഫോട്ടോകളും വിവരങ്ങളും തയ്യാറാക്കി വെക്കണം.'), ('V', 'V', 'പിന്നെ പേയ്മെന്റ് സ്വീകരിക്കാനും ഡെലിവറി ചെയ്യാനുമുള്ള പ്ലാൻ വേണം.'), ('A', 'wide', 'എന്നാൽ അത് ഇപ്പോൾ തന്നെ റെഡിയാക്കാം.')],
 'കൃത്യമായ ആസൂത്രണം ഉണ്ടായാൽ\nഓൺലൈൻ സ്റ്റോർ വിജയകരമാകും', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്നതിന് മുൻപ് ചിന്തിക്കേണ്ട കാര്യങ്ങൾ. വ്യക്തമായ പ്ലാൻ ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ എളുപ്പമാകും. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Key things to plan before starting an online store. Proper preparation makes operations smooth. Ask your questions below.',
 cap_mg='Online shop thudangumnpu chinthikkenda karyangal. Vyakthamaya plan undenkil karyangal eluppamakum. Ningalude samsayangal chodikkoo.')
