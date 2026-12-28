# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd176', 'education_agent', 'B', 'classroom', 'Excel-il leads: എന്താണു പ്രശ്നം?', [('A', 'wide', 'ആദർശേ, എക്സൽ ഷീറ്റിൽ ലീഡ്സ് സൂക്ഷിക്കുന്നതിൽ എന്താണ് പ്രശ്നം?'), ('V', 'V', 'നിമ്മീ, ആളുകൾ കൂടുമ്പോൾ എക്സൽ കൈകാര്യം ചെയ്യാൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ്?'), ('V', 'wide', 'ആരൊക്കെ വിളിച്ചു എന്ന് ട്രാക്ക് ചെയ്യാൻ കഴിയില്ല.'), ('V', 'V', 'ഡാറ്റ നഷ്ടപ്പെടാൻ സാധ്യതയും വളരെ കൂടുതലാണ്.'), ('A', 'A', 'പിന്നെ എന്താണ് ഇതിന് നല്ല വഴി?'), ('V', 'wide', 'ഒരു കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം ഉപയോഗിക്കുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇത് മാറ്റാൻ നോക്കാം.')],
 'എക്സൽ ഷീറ്റ് ഒഴിവാക്കൂ\nസിസ്റ്റത്തിലേക്ക് മാറു', topics.CTAS['crm'][0], theme='new',
 cap_ml='എക്സൽ ഷീറ്റിൽ ലീഡ്സ് സൂക്ഷിക്കുന്നത് കൊണ്ടുള്ള ബുദ്ധിമുട്ടുകൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? നിങ്ങളുടെ ബിസിനസിൽ ഇത് മാറ്റാൻ സമയമായോ?',
 cap_en='Do you know the difficulties of keeping leads in an Excel sheet? Is it time to change this in your business?',
 cap_mg='Excel sheet-il leads sookshikkunnathu kondulla buddhimuttukal enthokkeyannu അറിയാമോ? Ningalude business-il ithu mattan samayamayo?')
