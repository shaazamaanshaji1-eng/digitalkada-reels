# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd324', 'nri_seller', 'A', 'gulfoffice', 'ഓൺലൈൻ കട വിദേശത്തിരുന്ന്\nനടത്താമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഓൺലൈൻ ഷോപ്പ് എങ്ങനെ നോക്കി നടത്തും?'), ('V', 'V', 'ഷഹാനേ, ഓർഡറുകളും സ്റ്റോക്കും ദിവസവും ആര് മാനേജ് ചെയ്യും എന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'പ്രവർത്തനങ്ങൾ എങ്ങനെ നിയന്ത്രിക്കാൻ പറ്റും?'), ('V', 'wide', 'പ്രൊഡക്റ്റ് ഫോട്ടോസ്, സ്റ്റോക്ക്, നോട്ടിഫിക്കേഷൻ എന്നിവ സിസ്റ്റമാറ്റിക് ആക്കണം.'), ('V', 'V', 'ഡെലിവറി ടീമുമായി കൃത്യമായ ആശയവിനിമയം ഉറപ്പാക്കുകയും വേണം.'), ('A', 'wide', 'വ്യക്തമായ പ്ലാൻ ഉണ്ടെങ്കിൽ ഇത് എളുപ്പത്തിൽ ചെയ്യാം.')],
 'കൃത്യമായ സിസ്റ്റം\nഏത് നാട്ടിൽ നിന്നും ബിസിനസ്', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സ് ഓൺലൈനായി എങ്ങനെ മാനേജ് ചെയ്യാം? സ്റ്റോക്കും ഓർഡറുകളും കൈകാര്യം ചെയ്യാൻ അറിയേണ്ട കാര്യങ്ങൾ. വിദേശത്തിരുന്ന് കട നടത്തുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Managing a store in Kerala while working in the Gulf? Set up daily operations, inventory management, and shipping procedures clearly. Send this to a friend running a business from abroad.',
 cap_mg='Gulf-ilirunnu naattile shop online aayi nadathaamo? Ordersum stockum manage cheyyaan eethu vazhi? Gult-il ulla koottukaaranu idhu ayachu kodukkoo.')

duo('spd325', 'handmade_seller', 'B', 'canteen', 'ഓൺലൈൻ സ്റ്റോർ ചെലവ്\nതീരുമാനിക്കുന്നത് എന്ത്?', [('A', 'wide', 'അമലേ, ഓൺലൈൻ വെബ്സൈറ്റ് ഉണ്ടാക്കാൻ എത്ര ചെലവ് വരും?'), ('V', 'V', 'ആതിരേ, ഫീച്ചറുകളും പേജുകളുടെ എണ്ണവും അനുസരിച്ചാണ് ചെലവ് മാറുന്നത്.'), ('A', 'A', 'എല്ലാ വെബ്സൈറ്റിനും ഒരേ തുകയല്ലേ?'), ('V', 'wide', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ്, ആവശ്യമായ സൗകര്യങ്ങൾ എന്നിവ തുക നിശ്ചയിക്കുന്നു.'), ('V', 'V', 'കൃത്യമായ പ്ലാൻ അനുസരിച്ച് മാത്രമേ കൃത്യമായ ബജറ്റ് അറിയാൻ സാധിക്കൂ.'), ('A', 'wide', 'ആദ്യമേ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുന്നത് നന്നായിരിക്കും.')],
 'ആവശ്യങ്ങൾ മനസ്സിലാക്കൂ\nബജറ്റ് കൃത്യമാക്കൂ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഒരു ബിസിനസ് വെബ്സൈറ്റിന്റെ നിർമ്മാണ ചെലവ് എന്തിനെയൊക്കെ അടിസ്ഥാനമാക്കിയാണ് മാറുന്നത്? ഫീച്ചറുകളും പേജുകളും തിരഞ്ഞെടുക്കും മുൻപ് അറിയേണ്ട കാര്യങ്ങൾ. വെബ്സൈറ്റ് പണിയും മുൻപ് ഇത് ചിന്തിക്കൂ.',
 cap_en='What factors actually determine the total cost of building an e-commerce website? Learn why features, hosting, and maintenance requirements create variations. Are you planning a site for your business?',
 cap_mg='Online store thudangum munpu cost ne kkurichu ariyoo. Featuresum hostingum engane baadhikkum? Website plan cheyyunundo?')
