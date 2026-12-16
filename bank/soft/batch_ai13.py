# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swt060', 'agency', 'B', 'office', '3 കാര്യം: സോഫ്റ്റ്വെയർ പണിയും മുൻപ്.', [('A', 'wide', 'രാഹുലേ, സോഫ്റ്റ്വെയർ പണിയും മുൻപ് എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, ആദ്യം നിങ്ങളുടെ പ്രോസസ് സ്റ്റെപ്പ് ബൈ സ്റ്റെപ്പ് എഴുതുക.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രയോജനം?'), ('V', 'wide', 'ആരെല്ലാം ഇത് ഉപയോഗിക്കുന്നു എന്ന് വ്യക്തമാകും.'), ('V', 'V', 'മാത്രമല്ല, എന്ത് റിപ്പോർട്ടുകളാണ് വേണ്ടതെന്നും അറിയാം.'), ('A', 'wide', 'ഇത് ആദ്യമേ എഴുതി വെക്കുന്നത് നല്ലതാണല്ലേ?')],
 'പ്രോസസ് എഴുതി വെച്ചാൽ\nപണി എളുപ്പമാകും', topics.CTAS['soft'][0], theme='tip',
 cap_ml='സോഫ്റ്റ്വെയർ നിർമ്മിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ പ്രോസസ് കൃത്യമായി എഴുതി വെക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='Write down your process step by step before building software. Here is why it helps.',
 cap_mg='Software paranju kodukkunnathinu munpu process ezhuthi vekkuka. Ithu eppol cheyyണം?')
