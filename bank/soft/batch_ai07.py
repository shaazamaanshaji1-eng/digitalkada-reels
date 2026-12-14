# soft: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd032', 'manufacturer', 'A', 'office', 'സ്റ്റാഫ് മാറിയാൽ പ്രോസസ്സും മാറോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് മാറുമ്പോൾ ഓർഡർ രേഖകൾ തെറ്റാൻ തുടങ്ങും.'), ('V', 'V', 'നേഹേ, എന്തെങ്കിലും സ്ഥിരമായ രീതിയില്ലേ?'), ('A', 'A', 'പ്രോസസ്സ് സ്റ്റാഫിൽ നിന്ന് പ്രത്യേകം ഇറക്കി വെക്കണം.'), ('V', 'wide', 'പ്രോസസ്സ് മാറുന്നില്ല, സോഫ്റ്റ്വെയർ മാത്രം മതി.')],
 'സ്റ്റാഫ് മാറാം,\nപ്രോസസ്സ് മാറ്റരുത്.', topics.CTAS['soft'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ ബിസിനസ് തടസ്സപ്പെടരുത്. പ്രോസസ്സ് ഡോക്യുമെന്റ് ചെയ്താൽ സമയം ലാഭിക്കാം. നിങ്ങളുടെ കമ്പനിയിൽ പ്രോസസ്സ് എഴുതിയോ? മാനുഫാക്ചറിംഗ് യൂണിറ്റുകൾക്ക് അത്യാവശ്യം.',
 cap_en='Staff changes should not stop your business. Documenting processes saves time. Have you written down your processes? Essential for manufacturing units.',
 cap_mg='Staff mathil business thadbappadaru. Process document cheythil time lahibikkam. Ningalude company-il process ithuthiyo? Manufacturing units-kku athiavashyam.')
