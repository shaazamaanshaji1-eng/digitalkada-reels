# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd264', 'home_baker', 'B', 'home', 'ഹോം ബേക്കറിക്ക് ഡെലിവറി\nഎങ്ങനെ പ്ലാൻ ചെയ്യാം?', [('A', 'wide', 'അരുണേ, ഹോം ബേക്കറി സാധനങ്ങൾ ഓൺലൈൻ വഴി കൊടുക്കുമ്പോൾ ഡെലിവറി എങ്ങനെ ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, കൃത്യമായ ഒരു ഷിപ്പിംഗ് പ്ലാൻ ആദ്യമേ തയ്യാറാക്കണം.'), ('A', 'A', 'കേക്കാകുമ്പോൾ പെട്ടെന്ന് ചീത്തയാവില്ലേ?'), ('V', 'wide', 'അതുകൊണ്ട് നിങ്ങളുടെ ഏരിയയിൽ എത്തിക്കാൻ പറ്റിയ ലോക്കൽ കൊറിയർ സേവനം കണ്ടെത്തണം.'), ('V', 'V', 'ഓർഡർ വൈകിയാൽ റിട്ടേൺ പോളിസി എന്താണെന്ന് വെബ്സൈറ്റിൽ വ്യക്തമാക്കുകയും വേണം.'), ('A', 'wide', 'എന്നാൽ അനുയോജ്യമായ കൊറിയർ പങ്കാളിയെ കണ്ടെത്താം.')],
 'ഡെലിവറി പ്ലാൻ കൃത്യമാക്കൂ\nബിസിനസ്സ് വളർത്തൂ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഹോം ബേക്കിംഗ് ബിസിനസ് ചെയ്യുന്നവർക്ക് ഉൽപ്പന്നങ്ങൾ കേടുപാടുകൾ കൂടാതെ എത്തിക്കാൻ നല്ലൊരു ഡെലിവറി പ്ലാൻ വേണം. റിട്ടേൺ പോളിസി വ്യക്തമാക്കുന്നത് ഉപഭോക്താക്കളുടെ വിശ്വാസം കൂട്ടും. കൂടുതൽ വിവരങ്ങൾക്ക് വിവരങ്ങൾ നോക്കൂ.',
 cap_en='Managing food delivery for your online home bakery business in Kerala needs proper shipping policies. Choose local courier options carefully to ensure product quality and customer trust. Learn how to plan delivery.',
 cap_mg='Home baker-maarkk online store thudangumbol delivery engane plan cheyyaam? Local courier services use cheythu nalla shipping plan undaakkoo. Ariyaan thazhe nokkoo.')

duo('spd265', 'spices_export', 'A', 'office', 'മാർക്കറ്റ്പ്ലേസോ സ്വന്തം സൈറ്റോ\nസ്പൈസസ് വിൽക്കാൻ നല്ലത്?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ബ്രാൻഡ് സുഗന്ധവ്യഞ്ജനങ്ങൾ വിൽക്കാൻ സ്വന്തം വെബ്സൈറ്റോ അമസോൺ പോലുള്ള ഇടങ്ങളോ നല്ലത്?'), ('V', 'V', 'നേഹേ, രണ്ടിനും വ്യത്യാസങ്ങളുണ്ട്.'), ('A', 'A', 'ഏതാണ് കൂടുതൽ ലാഭകരം?'), ('V', 'wide', 'മാർക്കറ്റ്പ്ലേസിൽ ആളുകൾ തിരഞ്ഞെത്തും, പക്ഷേ അവിടെ അവരുടെ നിബന്ധനകളും കമ്മീഷനും നൽകേണ്ടി വരും.'), ('V', 'V', 'സ്വന്തം വെബ്സൈറ്റാണെങ്കിൽ ഉപഭോക്താക്കൾ നിങ്ങളുടെ നിയന്ത്രണത്തിലും സ്വന്തം ബ്രാൻഡിലും നിൽക്കും.'), ('A', 'wide', 'അപ്പോൾ സ്വന്തം സൈറ്റ് ഉണ്ടാക്കുന്നതാണ് ബ്രാൻഡിന് നല്ലത്.')],
 'സ്വന്തം ബ്രാൻഡ് നിർമ്മിക്കൂ\nവെബ്സൈറ്റ് സ്വന്തമാക്കൂ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്പൈസസ് ബിസിനസ്സ് ചെയ്യുന്നവർക്ക് സ്വന്തം വെബ്സൈറ്റ് ഉണ്ടാക്കുന്നതും അമസോൺ പോലുള്ള വലിയ മാർക്കറ്റ്പ്ലേസിൽ വിൽക്കുന്നതും വ്യത്യസ്ത അനുഭവമാണ്. സ്വന്തം കസ്റ്റമർ ഡാറ്റയും ബ്രാൻഡ് മൂല്യവും വേണമെങ്കിൽ സ്വന്തം വെബ്സൈറ്റാണ് അനുയോജ്യം. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Choosing between your own online shop and third-party marketplaces for selling Kerala spices online. Own websites help build long-term brand equity and customer control. What is your choice? Comment below.',
 cap_mg='Spices export-nu own website aano marketplace aano nallath? Swantham brand build cheyyaan own site mathrame sahayeekkoo. Ningalude abhiprayam thazhe parayoo.')

duo('spd266', 'handmade_seller', 'B', 'canteen', 'ഓൺലൈൻ ഓർഡർ വരുന്നത്\nഎങ്ങനെ പെട്ടെന്ന് അറിയാം?', [('A', 'wide', 'അമലേ, ഹാൻഡ്മെയ്ഡ് കരകൗശല വസ്തുക്കൾ വെബ്സൈറ്റിൽ വിൽക്കുമ്പോൾ പുതിയ ഓർഡർ അറിയാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'ആതിരേ, ഓർഡർ നോട്ടിഫിക്കേഷൻ വഴി ഉപഭോക്താക്കൾക്കും നിങ്ങൾക്കും വിവരങ്ങൾ ഉടൻ ലഭിക്കും.'), ('A', 'A', 'അതിന് ഫോണിൽ സന്ദേശം വരുമോ?'), ('V', 'wide', 'ഇമെയിൽ വഴിയോ മറ്റ് മെസ്സേജിംഗ് സംവിധാനങ്ങൾ വഴിയോ വിവരങ്ങൾ നോട്ടിഫിക്കേഷനായി മാറ്റാം.'), ('V', 'V', 'ദിവസവും സ്റ്റോക്കും ഓർഡറുകളും ആര് കൈകാര്യം ചെയ്യും എന്നത് മുൻകൂട്ടി തീരുമാനിക്കണം.'), ('A', 'wide', 'ഓർഡർ അലേർട്ടുകൾ കൃത്യമായി സെറ്റ് ചെയ്യാം.')],
 'ഓർഡറുകൾ വേഗത്തിൽ അറിയൂ\nസേവനം മെച്ചപ്പെടുത്തൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പിൽ ഓർഡർ വരുമ്പോൾ പെട്ടെന്ന് അറിയാൻ ഇമെയിൽ അലേർട്ടുകൾ സെറ്റ് ചെയ്യാം. ദിവസവും സ്റ്റോക്ക് മാനേജ് ചെയ്യാനും ഓർഡറുകൾ അയക്കാനും ഒരാളെ ചുമതലപ്പെടുത്തുക. അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Get instant order notifications for your handmade online craft store in Kerala. Set up auto alerts to know every sale immediately and improve your fulfilment setup. Tell us your thoughts in comments.',
 cap_mg='Online shop-il order varumbol instant notification kittaan enthu cheyyaam? Order alerts setup cheythu sales vegam manage cheyyaam. Ningalude doubt thazhe type cheyyoo.')

duo('spd267', 'nri_seller', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്സ് വിദേശത്തിരുന്ന്\nഎങ്ങനെ നിയന്ത്രിക്കാം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പിലേക്ക് ആവശ്യമായ ഉൽപ്പന്നങ്ങളുടെ വിൽപ്പന നോക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷഹാനേ, പറ്റും, ഒരു ഓൺലൈൻ വെബ്സൈറ്റ് വഴി ഏത് നാട്ടിലിരുന്നും ഉൽപ്പന്നങ്ങളും സ്റ്റോക്കും നിയന്ത്രിക്കാം.'), ('A', 'A', 'ഉൽപ്പന്നങ്ങളുടെ വിവരങ്ങൾ എങ്ങനെ അപ്ഡേറ്റ് ചെയ്യും?'), ('V', 'wide', 'നല്ല ക്വാളിറ്റിയുള്ള പ്രോഡക്ട് ഫോട്ടോകളും വിലയും സ്റ്റോക്കും ഫോൺ വഴി തന്നെ ചേഞ്ചസ് വരുത്താം.'), ('V', 'V', 'നിങ്ങളുടെ അഭാവത്തിലും കട സുഗമമായി പ്രവർത്തിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ ഇതിനായി പ്ലാൻ ചെയ്യാം.')],
 'ലോകത്ത് എവിടെയിരുന്നും\nനിങ്ങളുടെ ബിസിനസ്സ് നോക്കൂ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഗൾഫിൽ ഇരുന്നുകൊണ്ട് തന്നെ നാട്ടിലെ ബിസിനസ് സ്റ്റോക്കുകളും ഓർഡറുകളും ഒരു വെബ്സൈറ്റ് വഴി പൂർണമായി നിയന്ത്രിക്കാം. പ്രോഡക്ട് വിവരങ്ങളും ക്വാളിറ്റി ചിത്രങ്ങളും വഴി ഓർഡറുകൾ എളുപ്പമാക്കൂ. കൂടുതൽ അറിയാൻ വിവരങ്ങൾ നോക്കൂ.',
 cap_en='Manage your Kerala business store stock and sales digitally while working abroad in the Gulf. Update product photos, inventory and details easily from anywhere. Check out more info today.',
 cap_mg='Gulf-il irunnu naattile business nannaayi manage cheyyaan online shop-nnu kazhiyum. Stock-um details-um phone vazhi update cheyyaam. Kooduthal ariyaan profile nokkoo.')

duo('spt269', 'boutique', 'B', 'cafe', '3 കാര്യം: ഓൺലൈൻ സൈറ്റിന്\nവേണ്ട പ്രധാന രേഖകൾ', [('A', 'wide', 'റോഷാ, ബുട്ടീക്കിനായി വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ പേയ്മെന്റ് ഗേറ്റ്വേ തയ്യാറാക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, 3 കാര്യങ്ങൾ പ്രധാനമാണ്. ഒന്ന്, ബിസിനസ്സിന്റെ കെവൈസി രേഖകൾ കൃത്യമായി നൽകുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഓരോ പേയ്മെന്റിനും വരുന്ന ട്രാൻസാക്ഷൻ സർവീസ് മാറ്റങ്ങൾ മനസ്സിലാക്കുക.'), ('V', 'V', 'മൂന്ന്, അക്കൗണ്ട് നിങ്ങളുടെ പേരിൽ തന്നെയാണെന്ന് ഉറപ്പ് വരുത്തുക.'), ('A', 'wide', 'ഈ 3 കാര്യങ്ങളും ഞാൻ ശ്രദ്ധിക്കാം.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nസുരക്ഷിതമായി തുടക്കം കുറിക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് വെബ്സൈറ്റിൽ പേയ്മെന്റ് ഗേറ്റ്വേ സെറ്റ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. കെവൈസി, ട്രാൻസാക്ഷൻ നിരക്കുകൾ, അക്കൗണ്ട് വിവരങ്ങൾ എന്നിവ ഓർക്കുക. സംശയങ്ങൾക്ക് താഴെ ടൈപ്പ് ചെയ്യൂ.',
 cap_en='3 crucial factors to verify when integrating a payment gateway for your Instagram boutique in Kerala. Keep your KYC documents ready and verify owner account details. Comment below for doubts.',
 cap_mg='Online shop website-il payment gateway aakkuvaan vendiya 3 karyangal. KYC details-um transaction norms-um ariyaan thazhe type cheyyoo.')

