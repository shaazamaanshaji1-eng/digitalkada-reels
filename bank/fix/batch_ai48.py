# fix: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd215', 'no_mobile_view', 'A', 'shop', 'ഫോണിൽ ശരിയായി കാണുന്നില്ലേ?', [('A', 'wide', 'സുരേഷേ, ഫോണിൽ നോക്കുമ്പോൾ വെബ്സൈറ്റ് ഡിസൈൻ മാറിപ്പോകുന്നു.'), ('V', 'V', 'ബിനൂ, എല്ലാ ഫോണുകളിലും ഇത് ശരിയായി കാണുന്നുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'ഇത് ശരിയാക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'റെസ്പോൻസീവ് ഡിസൈൻ ആണോ എന്ന് ഉറപ്പുവരുത്തുക.'), ('V', 'V', 'മൊബൈൽ വ്യൂ ശരിയല്ലെങ്കിൽ കസ്റ്റമേഴ്സ് മടങ്ങിപ്പോകും.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഫോണിൽ ഇത് പരിശോധിക്കാം.')],
 'മൊബൈൽ വ്യൂ\nതീർച്ചയായും പരിശോധിക്കണം', topics.CTAS['fix'][0], theme='faq',
 cap_ml='ഫോണിൽ നോക്കുമ്പോൾ വെബ്സൈറ്റ് ശരിയായി കാണുന്നുണ്ടോ? പലരും ഇത് ശ്രദ്ധിക്കാറില്ല. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Does your website look correct on mobile phones? Many people miss this. What do you think?',
 cap_mg='Phone-il nokkumbol website shariyayi kaanunnundo? Palarum ithu shraddhikkarilla. Ningalude abhiprayam enthannu?')

duo('fxd216', 'old_website', 'B', 'teashop', 'ലോഗിൻ വിവരങ്ങൾ കയ്യിലുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, പഴയ ഡെവലപ്പർ ആണ് വെബ്സൈറ്റ് ചെയ്തു തന്നത്.'), ('V', 'V', 'അനൂ, ഡൊമെയ്ൻ ലോഗിൻ നിങ്ങളുടെ കയ്യിലാണോ ഉള്ളത്?'), ('A', 'A', 'അത് അവരുടെ കയ്യിലാണ് ഇരിക്കുന്നത്.'), ('V', 'wide', 'അത് ഉടൻ നിങ്ങളുടെ പേരിലേക്ക് മാറ്റണം.'), ('V', 'V', 'അല്ലെങ്കിൽ പിന്നീട് വലിയ ബുദ്ധിമുട്ടാകും.'), ('A', 'wide', 'ഞാൻ അവരോട് ഉടൻ തന്നെ അത് ചോദിച്ചു വാങ്ങാം.')],
 'ഡൊമെയ്ൻ നിയന്ത്രണം\nനിങ്ങളുടെ കയ്യിൽ വേണം', topics.CTAS['fix'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ലോഗിൻ വിവരങ്ങൾ നിങ്ങളുടെ കയ്യിലാണോ? ഡെവലപ്പറെ മാറുന്നതിന് മുൻപ് ഇത് ശ്രദ്ധിക്കൂ.',
 cap_en='Do you have your website login details? Check this before changing developers.',
 cap_mg='Website login vivarangal ningalude kayyilano? Developer-e marunninu munpu ithu shraddhikkoo.')

duo('fxt217', 'nobody_updates', 'A', 'classroom', 'അപ്\u200cഡേറ്റ് ചെയ്തില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റ് ഉണ്ടാക്കിയ ശേഷം ഞാൻ നോക്കാറേയില്ല.'), ('V', 'V', 'നിമ്മീ, പ്ലഗിനുകൾ അപ്ഡേറ്റ് ചെയ്യാതിരുന്നാൽ പ്രശ്നമാണ്.'), ('A', 'A', 'എന്താണ് ഇത്ര വലിയ പ്രശ്നം വരുന്നത്?'), ('V', 'wide', 'സുരക്ഷാ പ്രശ്നങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'കൃത്യമായ ഇടവേളകളിൽ ബാക്ക്അപ്പ് എടുക്കുകയും വേണം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ ഇത് ശ്രദ്ധിക്കാം.')],
 'സൈറ്റ് സുരക്ഷിതമായി\n സൂക്ഷിക്കുക', topics.CTAS['fix'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് അപ്ഡേറ്റ് ചെയ്യാതെ വിട്ടാൽ എന്ത് സംഭവിക്കും? നിങ്ങളുടെ സൈറ്റ് ആരോഗ്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='What happens if you leave a website unupdated? Do you check your site health?',
 cap_mg='Website update cheyyathe vittal enthu sambhavikkum? Ningalude site aarogyam shraddhikkarundo?')
