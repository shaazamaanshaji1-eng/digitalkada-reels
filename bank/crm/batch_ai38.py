# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd169', 'education_agent', 'B', 'office', 'സ്റ്റാഫ് മാറുമ്പോൾ\nലീഡ്സ് നഷ്ടപ്പെടാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് മാറുമ്പോൾ പഴയ ലീഡുകൾ നഷ്ടപ്പെട്ടു പോകുന്നു.'), ('V', 'V', 'നേഹേ, സിആർഎം ഉണ്ടെങ്കിൽ ഈ പ്രശ്നം വരില്ല.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'എല്ലാ എൻക്വയറി വിവരങ്ങളും സിസ്റ്റത്തിൽ ഉണ്ടാകും.'), ('V', 'V', 'പുതിയ ആൾക്ക് കാര്യങ്ങൾ പെട്ടെന്ന് മനസ്സിലാക്കാം.'), ('A', 'wide', 'ഇനി ലീഡ്സ് നഷ്ടപ്പെടുമെന്ന പേടി വേണ്ട.')],
 'കസ്റ്റമർ വിവരങ്ങൾ സൂക്ഷിക്കൂ\nസിആർഎം ഉപയോഗിക്കൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ കസ്റ്റമർ വിവരങ്ങൾ നഷ്ടപ്പെടാറുണ്ടോ? സിആർഎം ഉണ്ടെങ്കിൽ എല്ലാം സുരക്ഷിതമായിരിക്കും. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you lose customer leads when staff changes? A CRM keeps all your lead details safe and accessible. Want to know more?',
 cap_mg='Staff മാറുമ്പോൾ leads നഷ്ടപ്പെടാറുണ്ടോ? CRM ഉണ്ടെങ്കിൽ വിവരങ്ങൾ safe ആയിരിക്കും. Details വേണമെങ്കിൽ comment ചെയ്യൂ.')
