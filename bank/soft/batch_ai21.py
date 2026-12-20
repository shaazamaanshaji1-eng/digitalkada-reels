# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd088', 'manufacturer', 'A', 'shop', 'റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയറോ അതോ\nകസ്റ്റം സോഫ്റ്റ്വെയറോ നല്ലത്?', [('A', 'wide', 'സുരേഷേ, കടയിലേക്ക് റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ വാങ്ങുന്നതാണോ സ്വന്തമായി ഉണ്ടാക്കുന്നതാണോ നല്ലത്?'), ('V', 'V', 'ബിനൂ, സാധാരണ ആവശ്യങ്ങൾക്ക് റെഡിമെയ്ഡ് ടൂളുകൾ മതിയാകും.'), ('A', 'A', 'കസ്റ്റം സോഫ്റ്റ്വെയർ എപ്പോഴാണ് വേണ്ടത്?'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ്സ് രീതി വളരെ പ്രത്യേകതയുള്ളതാണെങ്കിൽ കസ്റ്റം വേണം.'), ('V', 'V', 'ബില്ലിംഗും സ്റ്റോക്ക് രീതിയും അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കേണ്ടത്.'), ('A', 'wide', 'എന്നാൽ ഞങ്ങളുടെ ബിസിനസ് പ്രോസസ്സ് ആദ്യം പരിശോധിക്കാം.')],
 'ആവശ്യം അനുസരിച്ച് മാത്രം\nസോഫ്റ്റ്വെയർ തിരഞ്ഞെടുക്കൂ.', topics.CTAS['soft'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് റെഡിമെയ്ഡ് സോഫ്റ്റ്വെയർ മതിയോ അതോ കസ്റ്റം വേണമോ? നിങ്ങളുടെ പ്രവർത്തിക്കുന്ന രീതിക്ക് അനുസരിച്ചാണ് ഇത് തിരഞ്ഞെടുക്കേണ്ടത്. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Choosing between ready-made and custom software for your shop or business in Kerala. It depends on your unique business process and specific reporting needs. Which one fits your business best?',
 cap_mg='Ready-made software vs custom software: eethaanu ningalude business-inu nallathu? Ningalude working style anusarichu maathram theerumanikkuka. Ningal eethaanu upayogikkunnathu?')

duo('swd091', 'institute', 'B', 'classroom', 'സ്ഥാപനത്തിൽ സ്വന്തം ആപ്പ്\nആവശ്യമാണോ എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ സ്ഥാപനത്തിലേക്ക് സ്വന്തമായി ഒരു വെബ് ആപ്പ് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, നിലവിലുള്ള വിദ്യാർത്ഥികളുടെ വിവരങ്ങളും ഫീസും നോക്കാൻ ബുദ്ധിമുട്ടുണ്ടോ?'), ('A', 'A', 'അതെ, അത് വലിയൊരു പ്രോസസ്സ് ആണ്.'), ('V', 'wide', 'എങ്കിൽ നിലവിലെ ജോലികൾ എളുപ്പമാക്കാൻ കസ്റ്റം സിസ്റ്റം സഹായിക്കും.'), ('V', 'V', 'ആദ്യം ആവശ്യമായ ഫീച്ചറുകൾ എന്തൊക്കെയാണെന്ന് ലിസ്റ്റ് ചെയ്യൂ.'), ('A', 'wide', 'എന്നാൽ വേഗത്തിൽ ആ ആവശ്യങ്ങൾ കുറിച്ചെടുക്കാം.')],
 'ആവശ്യങ്ങൾ വ്യക്തമായാൽ\nസിസ്റ്റം എളുപ്പമാകും.', topics.CTAS['soft'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സ്ഥാപനത്തിന് സ്വന്തം വെബ് ആപ്പോ സിസ്റ്റമോ ആവശ്യമാണോ? നിങ്ങളുടെ ദൈനംദിന പ്രോസസ്സുകൾ എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ. ഇതിനെ കുറിച്ച് ചിന്തിച്ചിട്ടുണ്ടോ?',
 cap_en='Does your institute in Kerala need custom software? Identify your daily job processes and feature requirements before getting started. What features does your business need?',
 cap_mg='Institute-inu sontham software aavashyamaano? Daily work eluppamaakkaan aavashyamaaya features aadyam list cheyyoo. Ningalkku ithu aavashyamundo?')

duo('swt093', 'manufacturer', 'B', 'teashop', '3 കാര്യം: സോഫ്റ്റ്വെയർ\nചെയ്യുന്നതിന് മുൻപ് അറിയാൻ.', [('A', 'wide', 'വിഷ്ണൂ, നിർമ്മാണ സ്ഥാപനത്തിന് പുതിയ സോഫ്റ്റ്വെയർ പണിയുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, ഒന്നാമതായി, നിലവിലെ പ്രോസസ്സ് ഘട്ടം ഘട്ടമായി എഴുതി വെക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ആരൊക്കെയാണ് ഇത് ഉപയോഗിക്കുന്നത് എന്ന് വ്യക്തമാക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, ഉടമസ്ഥന് എന്തൊക്കെ റിപ്പോർട്ടുകളാണ് വേണ്ടതെന്ന് തീരുമാനിക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ആദ്യം തന്നെ വ്യക്തമാക്കാം.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nമികച്ച സിസ്റ്റം നൽകും.', topics.CTAS['soft'][0], theme='tip',
 cap_ml='സോഫ്റ്റ്വെയർ നിർമ്മിക്കുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. പ്രോസസ്സ്, ഉപയോഗിക്കുന്ന ആളുകൾ, ആവശ്യമായ റിപ്പോർട്ടുകൾ എന്നിവ വ്യക്തമായി പ്ലാൻ ചെയ്യുക. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ. ഇതിൽ ഏതാണ് നിങ്ങൾ ആദ്യം ചെയ്യുക?',
 cap_en='3 things to keep in mind before building software for your manufacturing business in Kerala. Document the process, users, and needed reports clearly. Which step will you start with?',
 cap_mg='3 kaaryam: software cheyyunnathinu munpu ariyaan. Process, users, reports enniva aadyam ezhuthi vekkaam. Ningal ithu cheythu thudangiyo?')

