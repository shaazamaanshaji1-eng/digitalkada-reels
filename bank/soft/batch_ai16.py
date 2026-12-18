# soft: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd071', 'service_business', 'A', 'teashop', 'റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ മതിയാകില്ലേ?', [('A', 'wide', 'വിഷ്ണൂ, റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ മതിയാകില്ലേ? കസ്റ്റം വേണോ?'), ('V', 'V', 'അനൂ, സാധാരണ ആവശ്യങ്ങൾക്ക് റെഡിമെയ്ഡ് മതി. പ്രത്യേക പ്രോസസ്സിന് കസ്റ്റം വേണം.'), ('A', 'A', 'എന്റെ ബിസിനസിന് പ്രത്യേക പ്രോസസ്സ് ഉണ്ട്.'), ('V', 'wide', 'അപ്പോൾ കസ്റ്റം സോഫ്റ്റ്വെയർ ഉപയോഗിച്ച് ബിസിനസിന് അനുയോജ്യമാക്കാം.'), ('V', 'V', 'പ്രോസസ്സ് എഴുതി വെച്ചാൽ സിസ്റ്റം ഉപയോഗം എളുപ്പമാകും.'), ('A', 'wide', 'ശരി, നാളെ പ്രോസസ്സ് ലിസ്റ്റ് തയ്യാറാക്കാം.')],
 'ബിസിനസിന് അനുയോജ്യമാക്കൂ\nഅസൂപ് സിസ്റ്റം ഉപയോഗിക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='സാധാരണ ആവശ്യങ്ങൾക്ക് റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ മതി. പ്രത്യേക പ്രോസസ്സിന് കസ്റ്റം സോഫ്റ്റ്വെയർ ആവശ്യം. നിങ്ങളുടെ ബിസിനസിലും ഇതേ ചോദ്യം ഉണ്ടോ?',
 cap_en='Ready-made software is enough for common needs. Custom software is needed for unique processes. Do you have this question for your business?',
 cap_mg='Ready-made software is enough for common needs. Custom software is needed for unique processes. Do you have this question for your business?')

