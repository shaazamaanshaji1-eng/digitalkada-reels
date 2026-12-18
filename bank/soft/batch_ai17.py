# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd073', 'manufacturer', 'A', 'canteen', 'റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ മതിയോ\nഅതോ കസ്റ്റം വേണോ?', [('A', 'wide', 'അമലേ, പുതിയ ഫാക്ടറിക്ക് റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ എടുത്താൽ മതിയോ?'), ('V', 'V', 'ആതിരേ, നിങ്ങളുടെ നിർമ്മാണ രീതി സാധാരണ പോലെയാണെങ്കിൽ റെഡിമെയ്ഡ് മതിയാകും.'), ('A', 'A', 'പക്ഷേ ഞങ്ങളുടെ പ്രോസസ്സുകൾ കുറച്ച് വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'എങ്കിൽ കസ്റ്റം സോഫ്റ്റ്വെയർ ആണ് നല്ലത്, അത് നിങ്ങളുടെ രീതിക്കനുസരിച്ച് മാറ്റാം.'), ('V', 'V', 'ബില്ലിംഗ് മുതൽ സ്റ്റോക്ക് വരെ നിങ്ങൾക്ക് വേണ്ട റിപ്പോർട്ടുകൾ അതിൽ കിട്ടും.'), ('A', 'wide', 'അതെയല്ലേ, പ്രോസസ്സ് ഇതിലേക്ക് മാറ്റാൻ നിർബന്ധിക്കപ്പെടില്ലല്ലോ.')],
 'രീതി നോക്കി\nതീരുമാനമെടുക്കൂ', topics.CTAS['soft'][0], theme='crm',
 cap_ml='ബിസിനസ്സിന് റെഡിമെയ്ഡ് സോഫ്റ്റ്\u200cവെയർ മതിയോ അതോ കസ്റ്റം വേണോ? നിങ്ങളുടെ പ്രോസസ്സുകൾക്ക് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ ഉപകാരപ്പെട്ടോ?',
 cap_en='Should you choose ready-made or custom software for your business? This video helps you decide based on your specific workflow. Was this helpful?',
 cap_mg='Business-inu ready-made software mathiyo atho custom venamo? Ningalude process-inu anusarichullath thiranjedukkan ithu sahayikkum. Ee video upakarappetto?')
