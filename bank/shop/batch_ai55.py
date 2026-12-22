# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd239', 'home_baker', 'A', 'shop', 'ഓൺലൈൻ ഓർഡറുകൾ ആര് മാനേജ് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, ഹോം ബേക്കർമാർക്ക് വെബ്സൈറ്റ് ഉണ്ടായാൽ ഓർഡറുകൾ തനിയെ വരുമോ?'), ('V', 'V', 'ബിനൂ, സൈറ്റ് വന്നാൽ മാത്രം പോരാ, അത് ദിവസവും നോക്കാൻ ഒരാൾ വേണം.'), ('A', 'A', 'അതായത് സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്യുന്നതും മറ്റും നമ്മൾ തന്നെ ചെയ്യണോ?'), ('V', 'wide', 'അതെ, പുതിയ ഓർഡറുകൾ നോക്കാനും സ്റ്റോക്ക് തീരുന്നത് മാറ്റാനും സമയം കണ്ടെത്തണം.'), ('V', 'V', 'ഓർഡർ നോട്ടിഫിക്കേഷൻ വരുന്നത് കൃത്യമായി ചെക്ക് ചെയ്യാൻ സിസ്റ്റം വേണം.'), ('A', 'wide', 'അപ്പോൾ വെബ്സൈറ്റ് മാനേജ് ചെയ്യാൻ ഒരു പ്ലാൻ കൂടി വേണം അല്ലേ?')],
 'സാങ്കേതികവിദ്യ പോലെ തന്നെ\nമാനേജ്മെന്റും പ്രധാനമാണ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് വെറുതെ തുടങ്ങിയാൽ പോരാ, അത് കൃത്യമായി മാനേജ് ചെയ്യണം. ഓർഡറുകൾ കൈകാര്യം ചെയ്യുന്ന രീതി അറിയൂ. കൂടുതൽ വിവരങ്ങൾ താഴെ.',
 cap_en="Starting an online shop isn't enough, management is key. Learn how to handle orders. More info below.",
 cap_mg='Online shop veruthe thudangiyal pora, athu krithyamayi manage cheyyannam. Order handle cheyyunna reethi ariyu.')

duo('spd241', 'home_baker', 'A', 'cafe', 'ഓൺ സൈറ്റോ മാർക്കറ്റ് പ്ലേസോ നല്ലത്?', [('A', 'wide', 'റോഷാ, ഹോം ബേക്കിംഗ് ബിസിനസിന് സ്വന്തം സൈറ്റ് വേണോ അതോ ആമസോൺ മതിയോ?'), ('V', 'V', 'ആൽവിനേ, സ്വന്തം സൈറ്റാകുമ്പോൾ നിങ്ങളുടെ ബ്രാൻഡും കസ്റ്റമേഴ്സും നിങ്ങളുടെ കയ്യിലുണ്ടാകും.'), ('A', 'A', 'മാർക്കറ്റ് പ്ലേസുകളിൽ വിൽക്കുമ്പോൾ ഉള്ള ഗുണം എന്താണ്?'), ('V', 'wide', 'അവിടെ കൂടുതൽ ആളുകൾ വരും, പക്ഷേ അവർക്ക് വലിയ കമ്മീഷൻ നൽകേണ്ടി വരും.'), ('V', 'V', 'നിങ്ങളുടെ ബ്രാൻഡിന് സ്വന്തമായൊരു വിലാസം വേണമെങ്കിൽ വെബ്സൈറ്റാണ് നല്ലത്.'), ('A', 'wide', 'അപ്പോൾ ലോങ്ങ് ടേം ബിസിനസിന് സ്വന്തം സൈറ്റ് തന്നെയാണ് നല്ലത് അല്ലേ?')],
 'ബ്രാൻഡ് വളർത്താൻ സ്വന്തം\nവെബ്സൈറ്റ് തന്നെയാണ് മികച്ചത്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റും മാർക്കറ്റ് പ്ലേസുകളും തമ്മിലുള്ള വ്യത്യാസം. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം? താഴെ വായിക്കൂ.',
 cap_en='Own website vs Marketplaces. Which one suits your business? Read more below.',
 cap_mg='Swantham website-um market place-ukalum thammilulla vyathyasam. Business-inu ethannu nallath? Thazhe vaayikku.')

