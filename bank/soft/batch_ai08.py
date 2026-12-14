# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd033', 'manufacturer', 'A', 'canteen', 'റെഡിമെയ്ഡ് സോഫ്റ്റ്\u200cവെയർ വേണോ അതോ\nകസ്റ്റം സോഫ്റ്റ്\u200cവെയർ വേണോ?', [('A', 'wide', 'അമലേ, പുതിയ സോഫ്റ്റ്\u200cവെയർ വാങ്ങുമ്പോൾ ഏതാണ് ലാഭകരം?'), ('V', 'V', 'ആതിരേ, നിങ്ങളുടെ ബിസിനസ് രീതികൾക്ക് മാറ്റം വരുത്താൻ തയ്യാറാണോ?'), ('A', 'A', 'ഇല്ല, നിലവിലുള്ള രീതിയിൽ തന്നെ കാര്യങ്ങൾ നടക്കണം.'), ('V', 'wide', 'എങ്കിൽ നിങ്ങളുടെ പ്രോസസ് അനുസരിച്ച് നിർമ്മിക്കുന്ന കസ്റ്റം സോഫ്റ്റ്\u200cവെയർ ആണ് നല്ലത്.')],
 'ബിസിനസ് രീതിക്ക് അനുയോജ്യമായത്\nതിരഞ്ഞെടുക്കുക', topics.CTAS['soft'][0], theme='new',
 cap_ml='നിങ്ങളുടെ മാനുഫാക്ചറിംഗ് ബിസിനസിന് ഏത് തരം സോഫ്റ്റ്\u200cവെയർ ആണ് നല്ലതെന്ന് അറിയാമോ? റെഡിമെയ്ഡ് ടൂളുകൾ എല്ലാ രീതികൾക്കും ഇണങ്ങണമെന്നില്ല. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Ready-made software vs custom software for your manufacturing unit. Choosing the right one depends on your unique business process. Do you prefer custom solutions?',
 cap_mg='Ready-made software venamo custom software venamo? Business process anusarichu software choose cheyyunnathaanu nallath. Ningalkku custom software aavashyamundo?')

duo('swd035', 'service_business', 'A', 'home', 'സ്റ്റാഫ് മാറിയാൽ ബിസിനസ്\nഡാറ്റ നഷ്ടപ്പെടാതിരിക്കാൻ', [('A', 'wide', 'അരുണേ, പഴയ സ്റ്റാഫ് പോയപ്പോൾ പല കസ്റ്റമർ ഡീറ്റെയിൽസും കിട്ടുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ഡാറ്റ മൊബൈലിലാണോ അതോ ഒരു സെൻട്രൽ സിസ്റ്റത്തിലാണോ?'), ('A', 'A', 'ഓരോരുത്തരും സ്വന്തം ഫോണിലാണ് കാര്യങ്ങൾ കുറിക്കുന്നത്.'), ('V', 'wide', 'ഒരു കോമൺ സോഫ്റ്റ്\u200cവെയർ ഉണ്ടെങ്കിൽ സ്റ്റാഫ് മാറിയാലും ഡാറ്റ അവിടെത്തന്നെ കാണും.')],
 'ഡാറ്റ സുരക്ഷിതമായി\nഒരിടത്ത് സൂക്ഷിക്കൂ', topics.CTAS['soft'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് ഡാറ്റ സ്റ്റാഫിന്റെ ഫോണിലാണോ ഇരിക്കുന്നത്? സ്റ്റാഫ് മാറിയാലും വിവരങ്ങൾ നഷ്ടപ്പെടാതിരിക്കാൻ ഒരു സെൻട്രൽ സിസ്റ്റം ആവശ്യമാണ്. നിങ്ങൾ എങ്ങനെയാണ് ഡാറ്റ സൂക്ഷിക്കുന്നത്?',
 cap_en='Protect your business data even when staff leaves. A central software system ensures your customer details stay with you. Is your data secure?',
 cap_mg='Staff maariyaal business data nashtapedaathirikkaan oru central system aavashyam aanu. Ningalude data ippol safe aano?')

duo('swd036', 'institute', 'A', 'classroom', 'എല്ലാ ബിസിനസിനും\nകസ്റ്റം ആപ്പുകൾ വേണോ?', [('A', 'wide', 'ആദർശേ, നമ്മുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ഒരു പുതിയ ആപ്പ് നിർമ്മിക്കണം.'), ('V', 'V', 'നിമ്മീ, സാധാരണ ആവശ്യങ്ങൾക്കാണോ അതോ പ്രത്യേക ഫീച്ചറുകൾ വേണോ?'), ('A', 'A', 'അറ്റൻഡൻസ് ലിസ്റ്റ് മാത്രം മതിയാകും.'), ('V', 'wide', 'എങ്കിൽ നിലവിലുള്ള ടൂളുകൾ നോക്കാം, പ്രത്യേകമായി ഒന്നും നിർമ്മിക്കേണ്ടതില്ല.')],
 'ആവശ്യമറിഞ്ഞു മാത്രം\nതീരുമാനമെടുക്കുക', topics.CTAS['soft'][0], theme='new',
 cap_ml='എല്ലാ ബിസിനസിനും കസ്റ്റം ആപ്പുകൾ ആവശ്യമുണ്ടോ? നിങ്ങളുടെ ആവശ്യം ലളിതമാണെങ്കിൽ നിലവിലുള്ള ടൂളുകൾ തന്നെ മതിയാകും. നിങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ആപ്പ് വേണോ?',
 cap_en='Does every business need custom apps? If your needs are simple, ready-made tools might be enough. What features does your business need?',
 cap_mg='Ella businessinu custom app venamo? Simple needs aanenkil ready-made tools madhiyaakum. Ningalkku enthu tharam app aanu aavashyam?')

duo('swt037', 'service_business', 'B', 'teashop', '3 കാര്യം: സോഫ്റ്റ്\u200cവെയർ\nവാങ്ങും മുൻപ് ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ സോഫ്റ്റ്\u200cവെയർ വാങ്ങുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'അനൂ, ആദ്യം നിങ്ങളുടെ പ്രോസസ്സ് അവർക്ക് മനസ്സിലായോ എന്ന് നോക്കുക.'), ('A', 'A', 'മെയിന്റനൻസ് എങ്ങനെയാണെന്ന് കൂടി ചോദിക്കണ്ടേ?'), ('V', 'wide', 'അതെ, ഡാറ്റ ബാക്കപ്പും സെക്യൂരിറ്റിയും എങ്ങനെയാണെന്ന് ഉറപ്പുവരുത്തണം.')],
 'കൃത്യമായി ചോദിച്ചാൽ\nനല്ലത് കിട്ടും', topics.CTAS['soft'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ സർവീസ് ബിസിനസിന് ഒരു സോഫ്റ്റ്\u200cവെയർ വാങ്ങുന്നതിന് മുൻപ് ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. പ്രോസസ്, മെയിന്റനൻസ്, ഡാറ്റ സെക്യൂരിറ്റി എന്നിവ പ്രധാനമാണ്. നിങ്ങൾ എന്തൊക്കെ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='3 things to check before buying business software. Focus on your process, maintenance, and data security. Are you planning to buy a new software?',
 cap_mg='3 kaaryam: Software vaangum munpu ithu sradhikkuka. Process, maintenance, pinne data security. Ningal software choose cheythittundo?')

