# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld122', 'wholesale', 'B', 'office', 'ആര് പണം തന്നു, ആര് തന്നില്ല?', [('A', 'wide', 'രാഹുലേ, ആര് പേ ചെയ്തു എന്ന് ട്രാക്ക് ചെയ്യാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ ബില്ലിംഗ് സിസ്റ്റം ഉപയോഗിച്ചാൽ ഇത് എളുപ്പമാകും.'), ('A', 'A', 'ബാങ്ക് അക്കൗണ്ട് നോക്കി നോക്കി മടുത്തു.'), ('V', 'wide', 'ആര് പണം തന്നു, ആര് തന്നില്ല എന്ന് ഡാഷ്ബോർഡിൽ കാണാം.'), ('V', 'V', 'ഓട്ടോമാറ്റിക് റസീപ്റ്റ് വഴി അക്കൗണ്ട് ക്ലിയർ ആയിരിക്കും.'), ('A', 'wide', 'ഇത് സമയം ഒരുപാട് ലാഭിക്കുമല്ലോ.')],
 'പണം തന്നവരെ ട്രാക്ക് ചെയ്യാൻ\nഡിജിറ്റൽ ബില്ലിംഗ് വേണം.', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ആരെല്ലാം പണം തന്നു എന്ന് അറിയാൻ ഓരോ തവണയും ബാങ്ക് നോക്കേണ്ടി വരാറുണ്ടോ? ഈ വഴി നോക്കൂ.',
 cap_en='Do you have to check the bank every time to see who paid? Try this method.',
 cap_mg='Aarellam panam thannu ennu ariyan oru thavanayum bank nokkendi vararundo? Ee vazhi nokku.')
