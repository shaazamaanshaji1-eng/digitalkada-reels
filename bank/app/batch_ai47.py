# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd222', 'nri_business', 'B', 'gulfoffice', 'ഗൾഫിലെ ബിസിനസിന്\nആപ്പ് വേണോ വെബ്സൈറ്റ്?', [('A', 'wide', 'ആസിഫേ, ഇവിടെ പുതിയൊരു ഷോപ്പ് തുടങ്ങുകയാണ്, ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ?'), ('V', 'V', 'ഷഹാനേ, ആളുകൾ എപ്പോഴും ഓർഡർ ചെയ്യുന്ന സാധനമാണെങ്കിൽ ആപ്പ് ആണ് നല്ലത്.'), ('A', 'A', 'വെബ്സൈറ്റ് കൊണ്ട് ഗുണമില്ലേ?'), ('V', 'wide', 'പുതിയ കസ്റ്റമേഴ്സ് നിങ്ങളെ ഗൂഗിളിൽ തിരയുമ്പോൾ വെബ്സൈറ്റ് ആണ് സഹായിക്കുക.'), ('V', 'V', 'തുടങ്ങുമ്പോൾ ഒരു വെബ്സൈറ്റ് ഉണ്ടാക്കി പിന്നീട് ആവശ്യാനുസരണം ആപ്പ് ചെയ്യുന്നതാണ് ബുദ്ധി.'), ('A', 'wide', 'അത് ശരിയാണ്, ആദ്യം വെബ്സൈറ്റിൽ തുടങ്ങാം.')],
 'ആദ്യം വെബ്സൈറ്റ്\nപിന്നെ ആപ്പ്', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഗൾഫിൽ ബിസിനസ് തുടങ്ങുന്നവർക്ക് വെബ്സൈറ്റാണോ ആപ്പാണോ നല്ലത്? രണ്ടിന്റെയും ഗുണങ്ങൾ അറിഞ്ഞു പ്ലാൻ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Website or App for your Gulf business? Plan wisely based on your business model. Comment for more details.',
 cap_mg='Gulf-il business thudangunnavarkku website aano app aano nallathu? Randintiyum gunangal arinju plan cheyyu.')

