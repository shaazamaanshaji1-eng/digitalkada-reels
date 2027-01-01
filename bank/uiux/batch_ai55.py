# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd270', 'nri_business', 'A', 'gulfoffice', 'ബിൽഡിംഗിന് മുൻപ് ടെസ്റ്റിംഗ് വേണം.', [('A', 'wide', 'ആസിഫേ, ആപ്പ് ഡിസൈൻ ചെയ്ത ഉടൻ ബിൽഡ് ചെയ്യാമോ?'), ('V', 'V', 'ഷഹാനേ, നേരെ ബിൽഡ് ചെയ്യുന്നത് ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ആദ്യം ഡിസൈൻ ടെസ്റ്റ് ചെയ്തു നോക്കണം.'), ('V', 'V', 'പ്രശ്നങ്ങൾ കണ്ടെത്താൻ ഇത് സഹായിക്കും.'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ ഇത് തീർക്കാം.'), ('A', 'wide', 'ഇപ്പോൾ കാര്യം മനസ്സിലായി.')],
 'ആദ്യം ടെസ്റ്റ് ചെയ്യൂ\nപിന്നെ കോഡ് ചെയ്യൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='ആപ്പ് ഡിസൈൻ ചെയ്ത ഉടൻ കോഡ് ചെയ്യാൻ തുടങ്ങാമോ? അറിയാൻ ഇത് കാണൂ.',
 cap_en='Should you start coding right after finishing the design? Watch this short tip.',
 cap_mg='App design cheytha udan code cheyyan thudangamo? Ariyan ee video kanu.')
