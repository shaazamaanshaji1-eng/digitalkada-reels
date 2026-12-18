# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd185', 'home_baker', 'A', 'home', 'ഹോം ബേക്കർക്ക് ശരിക്കും ഒരു\nവെബ്സൈറ്റ് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർക്ക് ഇൻസ്റ്റഗ്രാം മാത്രം പോരേ, വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'സ്നേഹേ, ഇൻസ്റ്റഗ്രാമിൽ മെസ്സേജ് നോക്കി ഓർഡർ എടുക്കുന്നത് തിരക്കുള്ളപ്പോൾ ബുദ്ധിമുട്ടാകില്ലേ?'), ('A', 'A', 'അതെയല്ലോ, പലപ്പോഴും മെസ്സേജുകൾ ശ്രദ്ധിക്കാൻ വൈകാറുണ്ട്.'), ('V', 'wide', 'അവിടെയാണ് ഒരു ഓൺലൈൻ ഷോപ്പിന്റെ മാറ്റം. കസ്റ്റമർക്ക് ഫോട്ടോയും വിലയും നോക്കി നേരിട്ട് ഓർഡർ ചെയ്യാം.'), ('V', 'V', 'സ്റ്റോക്ക് തീർന്നാൽ ഓട്ടോമാറ്റിക്കായി ഔട്ട് ഓഫ് സ്റ്റോക്ക് കാണിക്കാനും ഇതിലൂടെ പറ്റും.'), ('A', 'wide', 'അപ്പോൾ മെസ്സേജ് അയച്ച് കാത്തുനിൽക്കേണ്ടി വരില്ലല്ലോ, ഞാൻ ഇത് നോക്കട്ടെ.')],
 'ഓർഡറുകൾ ഇനി\nസിമ്പിളായി എടുക്കാം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഹോം ബേക്കർമാർക്ക് ഇൻസ്റ്റഗ്രാം വഴി മാത്രം ഓർഡർ എടുക്കുന്നത് ബുദ്ധിമുട്ടാണോ? ഒരു ചെറിയ ഓൺലൈൻ ഷോപ്പ് വഴി നിങ്ങളുടെ ബിസിനസ് എങ്ങനെ എളുപ്പമാക്കാം എന്ന് നോക്കൂ. നിങ്ങളുടെ സമയവും അധ്വാനവും ലാഭിക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Are you a home baker struggling with Instagram DMs for orders? A simple online shop can automate your order process and manage stock. Learn how to professionalize your baking business today.',
 cap_mg='Home bakers-nu Instagram vazhi mathram order edukunnath budhimuttaano? Oru sheriya online shop vazhi business engane simple aakkam ennu nokku. Ningalude samayam labhikkan ithu sahayikkum.')

duo('spd188', 'spices_export', 'B', 'classroom', 'ഓൺലൈൻ ബിസിനസ്സിൽ\nഡെലിവറി എങ്ങനെ നടത്താം?', [('A', 'wide', 'ആദർശേ, സ്പൈസസ് ഓൺലൈനായി വിൽക്കുമ്പോൾ പാഴ്സൽ അയക്കാൻ കൊറിയർ ഓഫീസിൽ തന്നെ പോകണോ?'), ('V', 'V', 'നിമ്മീ, അതിന്റ ആവശ്യമില്ല, ഡെലിവറി പാർട്ണേഴ്സിനെ വെബ്സൈറ്റുമായി കണക്ട് ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ അവർ വീട്ടിൽ വന്ന് പാഴ്സൽ എടുത്തോളുമോ?'), ('V', 'wide', 'അതെ, ഓർഡർ വരുമ്പോൾ തന്നെ ലേബൽ പ്രിന്റ് ചെയ്ത് അവർക്ക് കൈമാറാം.'), ('V', 'V', 'കസ്റ്റമർക്ക് ലിങ്ക് വഴി പാഴ്സൽ എവിടെ എത്തിയെന്ന് ട്രാക്ക് ചെയ്യാനും സാധിക്കും.'), ('A', 'wide', 'ഇത് കൊള്ളാലോ, വലിയ ബുദ്ധിമുട്ടില്ലാതെ സാധനങ്ങൾ അയക്കാമല്ലോ.')],
 'പാഴ്സൽ അയക്കാം\nവീട്ടിലിരുന്ന് തന്നെ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറി മാനേജ്മെന്റ് ഇനി എളുപ്പമാക്കാം. കൊറിയർ ഓഫീസുകൾ കയറിയിറങ്ങാതെ തന്നെ നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾ കസ്റ്റമറിലേക്ക് എത്തിക്കുന്നത് എങ്ങനെ എന്ന് നോക്കൂ. ട്രാക്കിംഗ് സംവിധാനങ്ങളും ഇതിലൂടെ ലഭ്യമാണ്.',
 cap_en='Streamline your online shop delivery without visiting courier offices. Learn how to integrate delivery partners for doorstep pickup and real-time tracking for your customers.',
 cap_mg='Online shoppile delivery manage cheyyan eppol eluppamaanu. Courier office-il pogaathe thanne products engane ayakkam ennu manassilaakku.')
