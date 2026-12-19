# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd100', 'real_estate', 'A', 'gulfoffice', 'റിയൽ എസ്റ്റേറ്റ് ലീഡുകൾ പലയിടത്താണോ?', [('A', 'wide', 'ആസിഫേ, പ്രോപ്പർട്ടി എൻക്വയറികൾ പലയിടത്താണ്.'), ('V', 'V', 'ഷഹാനേ, അത് സിആർഎം ഉപയോഗിച്ച് എളുപ്പമാക്കാം.'), ('A', 'A', 'ഇതുപോലെ ചെയ്യാൻ എന്താണ് വഴി?'), ('V', 'wide', 'ഓരോ ലീഡിന്റെയും നിലവിലെ അവസ്ഥ നോക്കാം.'), ('V', 'V', 'ഫോളോ അപ്പ് ഡേറ്റ് കൃത്യമായി വെക്കാം.'), ('A', 'wide', 'ഇത് വലിയ സഹായമാകും.')],
 'കൃത്യമായ ഫോളോ അപ്പ്\nവളരെ അത്യാവശ്യമാണ്', topics.CTAS['crm'][0], theme='new',
 cap_ml='റിയൽ എസ്റ്റേറ്റ് ബിസിനസിൽ ലീഡുകൾ കൈകാര്യം ചെയ്യാൻ സിആർഎം ഉപയോഗിക്കാം. എല്ലാ എൻക്വയറിയും ട്രാക്ക് ചെയ്യാം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Manage real estate leads easily with CRM. Track every inquiry. Send this to your business friends.',
 cap_mg='Real estate business-il leads കൈകാര്യം cheyyan CRM upayogikkam. Ella enquiryum track cheyyoo. Send this to friends.')
