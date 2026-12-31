# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('blt202', 'shop_owner', 'A', 'shop', '3 കാര്യം: ബില്ലിംഗ് ഓൺലൈൻ ആക്കുമ്പോൾ', [('A', 'wide', 'സുരേഷേ, കടയിലെ ബില്ലിംഗ് ഓൺലൈൻ ആക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം കൃത്യമായ ഇൻവോയ്സ് ഫോർമാറ്റ് തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പേയ്മെന്റ് ലിങ്കുകൾ വാട്സാപ്പിൽ അയക്കാൻ സംവിധാനം വേണം.'), ('V', 'V', 'മൂന്നാമതായി ആര് പേ ചെയ്തു എന്ന് ട്രാക്ക് ചെയ്യാൻ ആപ്പ് നോക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഞാൻ ഇനി ശ്രദ്ധിക്കാം.')],
 'ഓൺലൈൻ ബില്ലിംഗ് ശീലങ്ങൾ\nവ്യാപാരം ലളിതമാക്കൂ', topics.CTAS['bill'][0], theme='tip',
 cap_ml='കടയിലെ ബില്ലിംഗ് ഓൺലൈൻ ആക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഇടപാടുകൾ എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en="Let's see 3 important things to keep in mind when making shop billing online. This helps make transactions easy. Send this information to your business friends.",
 cap_mg='Kadayile billing online akkumpol shradhikkenda 3 pradhana karyangal endokkeayanennu nokkam. Idapadukal eluppamakkan ithu sahayıkkum. Ee vivaram ningalude business kuttukarkku ayachu kodukku.')

