# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd249', 'startup_founder', 'B', 'cafe', 'ആപ്പിൽ വലിയ അക്ഷരങ്ങൾ മാത്രം മതിയോ?', [('A', 'wide', 'റോഷാ, പ്രായമുള്ളവർക്കും ഉപയോഗിക്കാൻ പറ്റുന്ന രീതിയിൽ ആപ്പ് ഡിസൈൻ ചെയ്യുന്നത് എങ്ങനെ?'), ('V', 'V', 'ആൽവിനേ, വ്യക്തമായ ബട്ടണുകളും വായിക്കാൻ കഴിയുന്ന വലിയ അക്ഷരങ്ങളും നൽകണം.'), ('A', 'A', 'അത്രമാത്രം ചെയ്താൽ എല്ലാവർക്കും എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓരോ ഘട്ടങ്ങളും വളരെ കുറച്ച് ലളിതമാക്കുക കൂടി വേണം.'), ('V', 'V', 'സ്ക്രീനിലെ കാര്യങ്ങൾ ലളിതമാക്കിയാൽ ഏത് പ്രായക്കാർക്കും ആപ്പ് ഉപയോഗിക്കാം.'), ('A', 'wide', 'ഇനി മുതൽ ഉപയോഗ എളുപ്പത്തിന് മുൻഗണന നൽകാം.')],
 'എല്ലാവർക്കും ഉപയോഗിക്കാം\nഡിസൈൻ ലളിതമാക്കൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='പ്രായമായവർക്കും എളുപ്പത്തിൽ ഉപയോഗിക്കാവുന്ന മൊബൈൽ ആപ്പ് ഡിസൈൻ എങ്ങനെ തയ്യാറാക്കാം എന്ന് നോക്കാം. വ്യക്തമായ ബട്ടണുകളും എളുപ്പമുള്ള ഘട്ടങ്ങളും ഉപഭോക്താക്കൾക്ക് സഹായകരമാകും. നിങ്ങളുടെ ബിസിനസ്സ് ആപ്പ് കൂടുതൽ ലളിതമാക്കാൻ ഈ വിവരങ്ങൾ സഹായിക്കും.',
 cap_en='Learn how to design a mobile app that is easily accessible for older users as well. Clear buttons and fewer steps improve user experience across all age groups. Share your thoughts on simple app layouts.',
 cap_mg='Praayamullavarkkum eluppathil use cheyyaavunna mobile app design mechappaduthaan ulla vazhikal. Vyakthamaya buttons-um kuranja steps-um ethra eluppathil kaaryangal cheyyaan sahaayikkum. Ningalude doubt-ukal chodikkam.')

duo('uxt254', 'product_team', 'B', 'canteen', '3 കാര്യം: നല്ല ഡിസൈൻ ലഭിക്കാൻ', [('A', 'wide', 'അമലേ, വെബ്സൈറ്റിനോ ആപ്പിനോ നല്ല യുഎക്സ് ലഭിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആതിരേ, ഒന്ന്, ഉപഭോക്താക്കൾക്ക് എളുപ്പത്തിൽ കാര്യങ്ങൾ ചെയ്യാനുള്ള ലളിതമായ ബട്ടണുകൾ നൽകുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ചെറിയ ഫോൺ സ്ക്രീനുകളിലും വ്യക്തമായി വായിക്കാവുന്ന ഫോണ്ടുകൾ ഉപയോഗിക്കുക.'), ('V', 'V', 'മൂന്ന്, കോഡിംഗിന് മുൻപ് ഫിഗ്മ പ്രോട്ടോടൈപ്പ് നിർമ്മിച്ച് ടെസ്റ്റ് ചെയ്യുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഡിസൈനിൽ ഞാൻ ഉറപ്പാക്കാം.')],
 'ലളിതമായ ബട്ടണുകൾ\nവ്യക്തമായ ഡിസൈൻ ലേഔട്ട്', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='മികച്ച യുഐ/യുഎക്സ് ഡിസൈൻ ലഭിക്കാൻ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ലളിതമായ ബട്ടണുകൾ, വ്യക്തമായ ഫോണ്ടുകൾ, പ്രോട്ടോടൈപ്പ് ടെസ്റ്റിംഗ് എന്നിവ ഇതിൽ ഉൾപ്പെടുന്നു. കൂടുതൽ അറിയാൻ DESIGN എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential tips for achieving a great user experience in your web or mobile application. Focus on clear typography, simple buttons, and prototype testing. Comment DESIGN to know more.',
 cap_mg='Nalla UI/UX design labhikkaan sradhikkennda 3 kaaryangal. Clear fonts, simple buttons, Figma prototype testing ennivayaanu pradhaanam. Kooduthal ariyan DESIGN എന്ന് comment cheyyu.')

