# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd071', 'spices_export', 'A', 'office', 'ഡെലിവറി എങ്ങനെയാണ് ഓൺലൈൻ\nഷോപ്പിൽ കൈകാര്യം ചെയ്യുന്നത്?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ആയി ഉൽപ്പന്നങ്ങൾ ഓർഡർ കിട്ടുമ്പോൾ ഡെലിവറി എങ്ങനെ ചെയ്യണം?'), ('V', 'V', 'നേഹേ, കൊറിയർ അല്ലെങ്കിൽ പാർസൽ സർവീസുകളുമായി കരാർ ഉണ്ടാക്കി മുന്നോട്ട് പോകാം.'), ('A', 'A', 'കസ്റ്റമർക്ക് ട്രാക്കിംഗ് വിവരങ്ങൾ കൊടുക്കാനാകുമോ?'), ('V', 'wide', 'തീർച്ചയായും സാധിക്കും. ലൈവ് ട്രാക്കിംഗ് കോഡ് ഓർഡർ നോട്ടിഫിക്കേഷൻ വഴി നൽകാം.'), ('V', 'V', 'കൃത്യമായ റിട്ടേൺ പോളിസിയും ഷിപ്പിംഗ് പ്ലാനും ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'എന്നാൽ ഡെലിവറി പാർട്ണറെ കണ്ടെത്തി കാര്യങ്ങൾ എളുപ്പമാക്കാം.')],
 'വ്യക്തമായ ഷിപ്പിംഗ് പ്ലാനും\nലൈവ് ട്രാക്കിംഗും നൽകൂ.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഓർഡറുകൾ കൃത്യമായി ഡെലിവറി ചെയ്യാൻ എന്തൊക്കെ വേണം? കൊറിയർ സർവീസുകളും ട്രാക്കിംഗ് സംവിധാനങ്ങളും സെറ്റ് ചെയ്യുന്ന വഴി അറിയാം. കൂടുതൽ അറിയാൻ SHOP എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how to manage delivery and logistics for your online shop. Set up courier services and live tracking for smooth shipping. Comment SHOP to know more.',
 cap_mg='Online shop-ile orderukal krithyamaayi delivery cheyyaan enthokke venam? Courier servicukalum tracking samvidhaanangalum set cheyyunna vazhi ariyaam. Kooduthal ariyaan SHOP enn comment cheyyoo.')

duo('spd073', 'handmade_seller', 'A', 'canteen', 'ഓൺലൈൻ ഷോപ്പ് വെബ്സൈറ്റ്\nതുടങ്ങാൻ എന്തൊക്കെ തയ്യാറാക്കണം?', [('A', 'wide', 'അമലേ, ഒരു ഓൺലൈൻ സ്റ്റോർ നിർമ്മിക്കുന്നതിന് മുൻപ് എന്തൊക്കെ റെഡിയാക്കണം?'), ('V', 'V', 'ആതിരേ, നല്ല പ്രൊഡക്റ്റ് ഫോട്ടോകളും വിവരങ്ങളും വിലയും സ്റ്റോക്ക് വിവരങ്ങളും കൈയ്യിൽ വേണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെ വേണം?'), ('V', 'wide', 'പേയ്മെന്റ് ഗേറ്റ്വേയും ഷിപ്പിംഗ് പ്ലാനും റിട്ടേൺ പോളിസിയും കൃത്യമാക്കണം.'), ('V', 'V', 'ഇവ ദിവസവും ആരാണ് മാനേജ് ചെയ്യുന്നത് എന്ന് മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ആദ്യം തന്നെ റെഡിയാക്കി തുടങ്ങാം.')],
 'പ്രൊഡക്റ്റ് വിവരങ്ങളും ഷിപ്പിംഗ്\nപ്ലാനും ആദ്യം തയ്യാറാക്കൂ.', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ഉദ്ദേശിക്കുന്ന പ്രവാസികളായ കൂട്ടുകാർക്കായി ഈ വിവരങ്ങൾ പങ്കുവെക്കൂ. കൃത്യമായ പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ സൈറ്റ് എളുപ്പത്തിൽ തുടങ്ങാം. കൂടുതൽ വിവരങ്ങൾക്ക് SHOP എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning to launch an online store? Make sure to prepare product photos, delivery plans, and stock details in advance. Share this with your friends starting a business and comment SHOP for details.',
 cap_mg='Online shop thudangaan uddheshikkunna pravaasiyaaya koottukaarkkaayi ee vivarangal pankuveykkoo. Krithyamaaya planning undenkil site eluppathil thudangaam. Kooduthal vivarangalkk SHOP enn comment cheyyoo.')

duo('spt074', 'nri_seller', 'A', 'teashop', '3 കാര്യം: ഓൺലൈൻ ഷോപ്പ്\nതുടങ്ങാൻ അറിയേണ്ട പ്രധാന വിവരങ്ങൾ', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈൻ ഷോപ്പ് ചെയ്യുമ്പോൾ അറിയേണ്ട ഏറ്റവും പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ഒന്ന്, വ്യക്തമായ പ്രൊഡക്റ്റ് വിവരങ്ങളും നല്ല ഫോട്ടോകളും ഉണ്ടാവണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, സുരക്ഷിതമായ പേയ്മെന്റ് ഗേറ്റ്വേയും കെവൈസി രേഖകളും സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'മൂന്ന്, പാഴ്സലുകൾ അയക്കാൻ കൃത്യമായ ഷിപ്പിംഗ് അല്ലെങ്കിൽ ഡെലിവറി പ്ലാൻ വേണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശരിയായാൽ ബിസിനസ് റെഡി.')],
 'ഫോട്ടോകൾ, പേയ്മെന്റ്, ഡെലിവറി:\nഈ മൂന്നും ആദ്യം ക്രമീകരിക്കൂ.', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. നിങ്ങളുടെ ബിസിനസ് ഡിജിറ്റൽ ആക്കാൻ SHOP എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things you must know before starting an online shop in Kerala. Get your products, payment gateway, and shipping ready. Comment SHOP for more info.',
 cap_mg='Online shop thudangunnathin munp arinjirikkenda 3 pradhaana karyangal ivayaanu. Ningalude business digital aakkaan SHOP enn comment cheyyoo.')

