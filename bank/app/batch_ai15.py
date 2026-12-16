# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apt074', 'delivery_business', 'B', 'shop', '3 കാര്യം: ആപ്പ് ചെയ്യും മുമ്പ്', [('A', 'wide', 'സുരേഷേ, ഡെലിവറി ബിസിനസിന് ആപ്പ് വേണമെന്ന് സുഹൃത്ത് പറഞ്ഞു, ഇത് ശരിയാണോ?'), ('V', 'V', 'ബിനൂ, മൂന്ന് കാര്യം ആപ്പ് തുടങ്ങും മുൻപ് നിങ്ങൾ തീർച്ചയായും അറിഞ്ഞിരിക്കണം.'), ('A', 'A', 'ആദ്യത്തെ കാര്യം എന്താണ് എന്ന് പറഞ്ഞു തരാമോ?'), ('V', 'wide', 'ഒന്ന്: ആപ്ലിക്കേഷൻ ആൻഡ്രോയിഡ് പ്ലേ സ്റ്റോറിലും ഐഫോൺ സ്റ്റോറിലും നൽകണം.'), ('V', 'V', 'രണ്ട്: പുതിയ ഫോൺ വേർഷനുകൾക്ക് അനുസരിച്ച് ആപ്പ് അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ് എനിക്ക് മനസ്സിലാക്കിക്കൂടേ?'), ('V', 'wide', 'മൂന്ന്: കസ്റ്റമേഴ്സിന് അത് എത്രമാത്രം ഉപകാരപ്പെടും എന്ന് വിലയിരുത്തുക.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമായ വിവരമാണ്, നന്ദി.')],
 'ആപ്പ് തുടങ്ങും മുൻപ്\nഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കൂ', topics.CTAS['app'][0], theme='tip',
 cap_ml='ഡെലിവറി ബിസിനസ് നടത്തുന്നവർ ആപ്പ് ചെയ്യുന്നതിന് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക. അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these three important points in mind before building an app for your delivery service.',
 cap_mg='Delivery business nadathunnavar app cheyyunnathinu munp ee moonu karyangal orkkuka. Abhiprayangal comment cheyyoo.')
