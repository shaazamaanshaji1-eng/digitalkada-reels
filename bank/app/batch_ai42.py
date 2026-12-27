# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd199', 'nri_business', 'B', 'gulfoffice', 'ആപ്പ് ചെയ്യണോ അതോ വെബ്സൈറ്റ് മതിയോ?', [('A', 'wide', 'ആസിഫേ, ആപ്പ് വേണോ വെബ്സൈറ്റ് മതിയോ?'), ('V', 'V', 'ഷഹാനേ, ബിസിനസ് ലക്ഷ്യം എന്താണെന്ന് നോക്കൂ.'), ('A', 'A', 'ഞങ്ങൾക്ക് ചെറിയ ഷോപ്പാണ്.'), ('V', 'wide', 'എങ്കിൽ ഒരു വെബ്സൈറ്റ് മതിയാകും.'), ('V', 'V', 'എല്ലാവർക്കും ആപ്പ് വേണമെന്നില്ല.'), ('A', 'wide', 'ഞാൻ അത് ആലോചിച്ചു നോക്കാം.')],
 'ആവശ്യത്തിന് അനുസരിച്ച്\nതീരുമാനിക്കുക', topics.CTAS['app'][0], theme='crm',
 cap_ml='എല്ലാ ബിസിനസിനും ആപ്പ് വേണമെന്നില്ല. ആവശ്യത്തിന് അനുസരിച്ച് വെബ്സൈറ്റ് മതിയോ എന്ന് നോക്കാം. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Not every business needs an app. See if a website is enough for your needs. Tell your opinion.',
 cap_mg='Ella businessinum app venamennilla. Aavashyathinu anusarippikkuka. Tell your opinion.')
