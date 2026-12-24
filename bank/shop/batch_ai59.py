# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd254', 'boutique', 'B', 'shop', 'ബൂട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റോ\nഅതോ മാർക്കറ്റ്പ്ലേസോ നല്ലത്?', [('A', 'wide', 'സുരേഷേ, എന്റെ ഡ്രസ്സുകൾ വിൽക്കാൻ സ്വന്തം വെബ്സൈറ്റോ അതോ മാർക്കറ്റ്പ്ലേസോ നല്ലത്?'), ('V', 'V', 'ബിനൂ, മാർക്കറ്റ്പ്ലേസിൽ ആളുകൾ വേഗത്തിൽ കാണും, പക്ഷെ കമ്മീഷൻ നൽകണം.'), ('A', 'A', 'സ്വന്തം വെബ്സൈറ്റ് ആണെങ്കിലോ?'), ('V', 'wide', 'സ്വന്തം വെബ്സൈറ്റിൽ സ്വന്തം കസ്റ്റമേഴ്സും നിങ്ങളുടെ ബ്രാൻഡും മാത്രമായിരിക്കും.'), ('V', 'V', 'അവിടെ അവരുടെ നിയമങ്ങളല്ല, കസ്റ്റമർ ഡാറ്റയും നിങ്ങളുടെ കയ്യിൽ ഉണ്ടാകും.'), ('A', 'wide', 'എന്നാൽ ബ്രാൻഡ് വളർത്താൻ സ്വന്തം സൈറ്റ് തന്നെയാണ് നല്ലത്.')],
 'സ്വന്തം ബ്രാൻഡിന്\nസ്വന്തം വെബ്സൈറ്റ്', topics.CTAS['shop'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബൂട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ്പ്ലേസ് വേണോ? സ്വന്തം സൈറ്റാകുമ്പോൾ കസ്റ്റമർ ഡാറ്റയും ബ്രാൻഡും നിങ്ങളുടെ കയ്യിൽ സുരക്ഷിതമായിരിക്കും. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം?',
 cap_en='Should you sell your boutique products on your own website or a marketplace? Having your own website gives you complete control over your customer data and brand identity. Which strategy suits your business best?',
 cap_mg='Ningalude boutique-nu swantham website venamo atho marketplace venamo? Swantham site aakumbol customer data-yum brand-um ningalude kayyil surakshithamaayirikkum. Ningalude business-nu ethaanu anuyogyam?')

duo('spt256', 'boutique', 'B', 'shop', '3 കാര്യം: ഓൺലൈൻ കട\nതുടങ്ങും മുൻപ് അറിയാൻ', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ കട തുടങ്ങും മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഏതാണ്?'), ('V', 'V', 'ബിനൂ, ഒന്ന്, മികച്ച പ്രോഡക്റ്റ് ഫോട്ടോകളും സ്റ്റോക്ക് കണക്കും.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, കെവൈസി ഉള്ള പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സംവിധാനം.'), ('V', 'V', 'മൂന്ന്, കൃത്യമായ ഷിപ്പിങ് പ്ലാനും റിട്ടേൺ പോളിസിയും.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഞാൻ ആദ്യം റെഡിയാക്കാം.')],
 'കൃത്യമായ പ്ലാനിങ്\nവിജയകരമായ ഓൺലൈൻ കട', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് ആരംഭിക്കുന്നതിന് മുൻപ് അറിയേണ്ട 3 പ്രധാന കാര്യങ്ങൾ! പ്രോഡക്റ്റ് ഫോട്ടോകൾ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ, ഡെലിവറി പ്ലാൻ എന്നിവ ഉറപ്പാക്കൂ. ഇതിൽ ഏതാണ് നിങ്ങൾക്ക് അറിയേണ്ടത്?',
 cap_en='3 crucial things to know before launching your online store! Make sure you have product photos, payment gateways, and delivery plans ready. Which of these do you want to learn more about?',
 cap_mg='Online shop aarambhikkunnathinu munpu ariyenda 3 pradhaana kaaryangal! Product photo-kal, payment gateway, delivery plan enniva urappaakkoo. Ithil ethaanu ningalkku ariyendath?')

