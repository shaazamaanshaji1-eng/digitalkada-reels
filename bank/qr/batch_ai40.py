# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd189', 'bakery', 'A', 'office', 'ക്യൂആർ മെനു ആക്കാൻ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ബേക്കറിയിലേക്ക് ഒരു ക്യൂആർ മെനു ചെയ്യുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ ആവശ്യാനുസരണം സ്ക്രീനുകളുടെ എണ്ണവും ഫീച്ചറുകളും തീരുമാനിക്കണം.'), ('A', 'A', 'എല്ലാ കസ്റ്റമർക്കും ഒരുപോലെ ഓപ്പൺ ആകുമോ?'), ('V', 'wide', 'ആപ്പുകൾ ഒന്നും ഡൗൺലോഡ് ചെയ്യാതെ ഫോൺ ബ്രൗസറിൽ തനിയെ തുറക്കും.'), ('V', 'V', 'വെബ് പോസ്റ്റിംഗും ഫോൺ വ്യൂവും അനുയോജ്യമാണെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'അത് മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കാം.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്യൂ\nഡിജിറ്റൽ ആകാം', topics.CTAS['qr'][0], theme='new',
 cap_ml='ക്യൂആർ മെനു നിർമ്മിക്കുമ്പോൾ സ്ക്രീനുകളും ഫീച്ചറുകളും അനുയോജ്യമായി തിരഞ്ഞെടുക്കണം. കസ്റ്റമർക്ക് ആപ്പ് ഇല്ലാതെ കാണാം. സംശയങ്ങൾ കൂടുതൽ അറിയണോ?',
 cap_en='Planning a QR menu depends on required features and screens. Easy access without any app downloads. Want details on planning your site?',
 cap_mg='QR menu nirmmikkhumpol screens-um features-um anuyojyamayi thiranjedukkanam. Customer-kku app illathe kanam. Samsayangal kooduthal ariyanamoo?')

duo('qrd191', 'restaurant', 'A', 'hotellobby', 'ക്യൂആർ വഴിയുള്ള ഓർഡർ\nജീവനക്കാർക്ക് ഭാരമാകുമോ?', [('A', 'wide', 'ജെയ്സൺ, ക്യൂആർ സിസ്റ്റം കൊണ്ടുവന്നാൽ സ്റ്റാഫിന് ഉപയോഗിക്കാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'നീതൂ, ഇല്ല, സിസ്റ്റം ലളിതമാക്കിയാൽ ഓർഡറുകൾ കൃത്യമായി കൗണ്ടറിൽ ലഭിക്കും.'), ('A', 'A', 'അപ്പോൾ സംസാരിച്ച് സമയം കളയേണ്ടി വരില്ലേ?'), ('V', 'wide', 'ഇല്ല, പേപ്പർ ഓർഡറുകൾക്ക് പകരം സ്ക്രീനിൽ ഡിസ്പ്ലേ വരും.'), ('V', 'V', 'ജീവനക്കാരുടെ ജോലി എളുപ്പമാക്കാനാണ് ഇത്തരം സംവിധാനങ്ങൾ.'), ('A', 'wide', 'എന്നാൽ ഇത് പെട്ടെന്ന് സജ്ജമാക്കണം.')],
 'ജോലികൾ ലളിതമാക്കൂ\nസിസ്റ്റം സഹായിക്കും', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ മെനു ഓർഡറുകൾ ജീവനക്കാരുടെ ജോലി കൂടുതൽ ലളിതമാക്കാനാണ് സഹായിക്കുന്നത്. വ്യക്തമായ വിവരങ്ങൾ ഫോണിൽ ലഭിക്കും. കൂടുതൽ ചോദിക്കൂ.',
 cap_en='QR ordering makes overall operations smoother for store staff. Eliminates manual order errors. Send us your questions.',
 cap_mg='QR menu orders jeevanakkarude joli kooduthal lalithamakkanannu sahayikkunnathu. Vyakthamaya vivarangal phone-il labhikkum. Kooduthal chodikkoo.')
