# app: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd138', 'nri_business', 'B', 'gulfoffice', 'ഗൾഫിലെ ബിസിനസിന് ആപ്പ് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ ബിസിനസ് നടത്തുന്നവർക്ക് ആപ്പ് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, സ്ഥിരമായി ഓർഡർ ചെയ്യുന്ന കസ്റ്റമേഴ്സ് ഉണ്ടെങ്കിൽ ആപ്പ് ഉപകാരപ്പെടും.'), ('A', 'A', 'സാധാരണ വെബ്സൈറ്റ് കൊണ്ടു കാര്യം നടക്കില്ലേ?'), ('V', 'wide', 'വല്ലപ്പോഴും മാത്രം വരുന്ന കസ്റ്റമേഴ്സിന് നല്ലൊരു വെബ്സൈറ്റാവും കൂടുതൽ എളുപ്പം.'), ('V', 'V', 'ബിസിനസിന്റെ സ്വഭാവവും ഉപഭോക്താക്കളുടെ ആവശ്യവും അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കേണ്ടത്.'), ('A', 'wide', 'ആദ്യം ആവശ്യകത വ്യക്തമായി വിലയിരുത്താം.')],
 'ഗൾഫിൽ ബിസിനസ് ഉള്ള\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഗൾഫിൽ ബിസിനസ് നടത്തുന്നവർക്ക് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ? നിങ്ങളുടെ ബിസിനസ് രീതി അനുസരിച്ച് തീരുമാനിക്കൂ. ഗൾഫിൽ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Should Gulf-based businesses invest in an app or a website? It depends on your customer pattern. Send this to a friend doing business in the Gulf.',
 cap_mg='Gulf-il business ullavarukku app venamo website mathiyo? Gulf-il business cheyyunna koottukarkku ithu ayachukodukku.')
