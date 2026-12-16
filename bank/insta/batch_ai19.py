# insta: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd081', 'shop_owner', 'A', 'teashop', 'ഫോളോ ബോട്ടുകൾ\nഅക്കൗണ്ട് കളയുമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഫോളോവേഴ്സിനെ പെട്ടെന്ന് കൂട്ടാൻ ബോട്ടുകൾ ഉപയോഗിച്ചാൽ അക്കൗണ്ട് പോകുമോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, ഇൻസ്റ്റഗ്രാം അത്തരം അക്കൗണ്ടുകൾ പെട്ടെന്ന് തന്നെ കണ്ടെത്തി നീക്കം ചെയ്യും.'), ('A', 'A', 'ലൈക്ക് കൂട്ടുന്ന ബോട്ടുകളുടെ കാര്യവും അങ്ങനെ തന്നെയാണോ?'), ('V', 'wide', 'അതെ, റൂൾസ് ലംഘിക്കുന്ന ഏത് തേർഡ് പാർട്ടി ടൂളും അക്കൗണ്ടിന് അപകടമാണ്.'), ('V', 'V', 'യഥാർത്ഥ ഫോളോവേഴ്സിനെ കിട്ടാൻ നല്ല കണ്ടന്റ് ഉണ്ടാക്കുകയാണ് വേണ്ടത്.'), ('A', 'wide', 'ശരിയാണ്, ഷോർട്ട് കട്ട് നോക്കി അക്കൗണ്ട് കളയാതിരിക്കുന്നതാണ് ബുദ്ധി.')],
 'ഫേക്ക് ബോട്ടുകൾ\nഅക്കൗണ്ട് നശിപ്പിക്കും', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഫോളോവേഴ്സിനെയും ലൈക്കിനെയും കൂട്ടാൻ ബോട്ടുകൾ ഉപയോഗിക്കുന്നത് ഇൻസ്റ്റഗ്രാം നിയമങ്ങൾക്ക് വിരുദ്ധമാണ്. ഇത് അക്കൗണ്ട് നഷ്ടപ്പെടാൻ കാരണമാകും. വിവരങ്ങൾക്ക് ഇൻസ്റ്റ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Using bots to increase followers or likes can get your Instagram account banned. Always grow your audience organically. Comment INSTA for info.',
 cap_mg='Followers-ne koottan bots upayogikkunnathu Instagram rules-inu ethiraanu. Ithu account pokan karanamakum. Details-nu INSTA ennu comment cheyyu.')

duo('igd082', 'restaurant', 'A', 'canteen', '24 മണിക്കൂർ ലിമിറ്റ്\nഎന്താണ് സംഗതി?', [('A', 'wide', 'അമലേ, നമ്മുടെ റെസ്റ്റോറന്റിലേക്ക് വരുന്ന മെസ്സേജുകൾക്ക് എപ്പോഴും ഓട്ടോമാറ്റിക് മറുപടി പോകുമോ?'), ('V', 'V', 'ആതിരേ, കസ്റ്റമർ അവസാനം അയച്ച മെസ്സേജ് കഴിഞ്ഞ് 24 മണിക്കൂർ വരെ മാത്രമേ നമുക്ക് മറുപടി അയക്കാൻ പറ്റൂ.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ പിന്നെ മറുപടി നൽകാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പിന്നെ നമുക്ക് നേരിട്ട് മാത്രമേ മെസ്സേജ് അയക്കാൻ സാധിക്കൂ, ഓട്ടോമേഷൻ വർക്ക് ചെയ്യില്ല.'), ('V', 'V', 'സ്പാം തടയാൻ ഇൻസ്റ്റഗ്രാം വെച്ചിട്ടുള്ള ഒരു നിയമമാണിത്.'), ('A', 'wide', 'ഇതറിഞ്ഞത് നന്നായി, കസ്റ്റമർക്ക് വേഗം മറുപടി നൽകാൻ ശ്രദ്ധിക്കാം.')],
 'സമയപരിധി അറിഞ്ഞ്\nഓട്ടോമേഷൻ ചെയ്യുക', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷനിൽ 24 മണിക്കൂർ എന്ന സമയപരിധി ശ്രദ്ധിക്കേണ്ടതുണ്ട്. ഇതിനുള്ളിൽ മാത്രമേ സിസ്റ്റത്തിന് മറുപടി നൽകാൻ കഴിയൂ. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Instagram automation has a 24-hour window for replies. This is to prevent spamming. Make sure your system is set up correctly. Ask your questions.',
 cap_mg='Instagram automation-il 24 hours limit undu. Customer message ayachu 24 hours kazhinjal automation work aakilla. Doubts thazhe chothikkam.')

