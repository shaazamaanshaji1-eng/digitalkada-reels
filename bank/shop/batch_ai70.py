# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd311', 'nri_seller', 'B', 'gulfoffice', 'പേയ്മെന്റ് ഗേറ്റ്വേ എന്ന്\nപറഞ്ഞാൽ എന്താണ്?', [('A', 'wide', 'ആസിഫേ, ഓൺലൈൻ ബിസിനസിൽ പേയ്മെന്റ് ഗേറ്റ്വേ എന്ന് പറഞ്ഞാൽ എന്താണ് സംഭവം?'), ('V', 'V', 'ഷഹാനേ, വെബ്സൈറ്റ് വഴി കസ്റ്റമറിൽ നിന്ന് യുപിഐയോ കാർഡോ ഉപയോഗിച്ച് പണം വാങ്ങുന്ന സിസ്റ്റമാണിത്.'), ('A', 'A', 'ഇത് സെറ്റ് ചെയ്യാൻ എന്തെങ്കിലും കാര്യങ്ങൾ ശ്രദ്ധിക്കാനുണ്ടോ?'), ('V', 'wide', 'ഇതിന് കമ്പനിയുടെ കെവൈസി വിവരങ്ങൾ നൽകേണ്ടി വരും.'), ('V', 'V', 'ഓരോ ഇടപാടിനും ചെറിയ പേയ്മെന്റ് ഫീസ് ഉണ്ടെന്ന് ഓർക്കണം.'), ('A', 'wide', 'രേഖകൾ എല്ലാം ശരിയാക്കിയിട്ട് ഗേറ്റ്വേ കണക്ട് ചെയ്യാം.')],
 'പേയ്മെന്റ് ഗേറ്റ്വേ വേണം\nഓൺലൈൻ പണം വാങ്ങാൻ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പിൽ പേയ്മെന്റ് ഗേറ്റ്വേ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് അറിയാമോ? കെവൈസി രേഖകളും ട്രാൻസാക്ഷൻ ഫീസും ഇതിൽ പ്രധാനമാണ്. നിങ്ങളുടെ സൈറ്റിൽ പേയ്മെന്റ് സൗകര്യം ഒരുക്കേണ്ടേ?',
 cap_en='Learn how a payment gateway helps your Kerala online store accept UPI and card payments. Get insights on KYC requirements and transaction fees. Want to integrate payments smoothly?',
 cap_mg='Online shop-il payment gateway engane work cheyyunnu enn ariyaamo? KYC documents-um transaction fee-യും pradhaanam aanu. Payment system ready aakkaamo?')

duo('spd314', 'boutique', 'B', 'shop', 'ഓൺലൈൻ ഷോപ്പ് വേണോ\nഇൻസ്റ്റഗ്രാം മതിയോ?', [('A', 'wide', 'സുരേഷേ, ബൂട്ടീക് ഡ്രസ്സുകൾ വിൽക്കാൻ ഇൻസ്റ്റഗ്രാം മാത്രം പോരേ, വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'ബിനൂ, ഇൻസ്റ്റഗ്രാം വഴി ആളുകൾ കാണും, പക്ഷേ പണം വാങ്ങാനും ഓർഡർ എടുക്കാനും സൈറ്റാണ് നല്ലത്.'), ('A', 'A', 'രണ്ടും കൂടെ എങ്ങനെ കൊണ്ടുപോകാം?'), ('V', 'wide', 'ഇൻസ്റ്റഗ്രാം വഴി ആളുകളെ എത്തിച്ച് വെബ്സൈറ്റ് വഴി ഓർഡറുകൾ സ്വീകരിക്കാം.'), ('V', 'V', 'ഇത് സ്റ്റോക്ക് കൃത്യമായി അറിയാനും കസ്റ്റമർ വിവരങ്ങൾ സൂക്ഷിക്കാനും സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ ഓൺലൈൻ കട കൂടി തുടങ്ങാൻ പ്ലാൻ ചെയ്യാം.')],
 'കട തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം മാത്രം ഉപയോഗിച്ച് ബിസിനസ് നടത്തുന്നതിനേക്കാൾ വെബ്സൈറ്റ് ഉണ്ടാക്കുന്നതിന്റെ നേട്ടങ്ങൾ എന്തെല്ലാം? ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Is Instagram enough or do you need a full website for your boutique in Kerala? Learn how combining both drives structured sales. Send this to a friend starting a shop.',
 cap_mg='Instagram mathram podhe website venamo boutique business-nu? Both combine cheythu sales valartham. Kada thudangaan agrahikkunna koottukaaranu eevideo ayachukodukkoo.')
