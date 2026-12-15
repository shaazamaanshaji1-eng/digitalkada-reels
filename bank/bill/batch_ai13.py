# bill: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld059', 'shop_owner', 'B', 'shop', 'വാട്സാപ്പിൽ പേയ്മെന്റ് ലിങ്ക്\nഅയക്കുന്നത് എങ്ങനെ എന്ന് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ കസ്റ്റമർമാർക്ക് വാട്സാപ്പിൽ പേയ്മെന്റ് ലിങ്ക് എങ്ങനെ അയക്കാം?'), ('V', 'V', 'ബിനൂ, പേയ്മെന്റ് ഗേറ്റ്വേ പോർട്ടൽ വഴി ലിങ്ക് ഉണ്ടാക്കി വാട്സാപ്പിൽ ഷെയർ ചെയ്യാം.'), ('A', 'A', 'ഇതിന് ബിസിനസ്സ് കെവൈസി വേണമെന്നു കേട്ടല്ലോ?'), ('V', 'wide', 'അതെ, ബാങ്ക് അക്കൗണ്ടും ബിസിനസ്സ് രേഖകളും നൽകി കെവൈസി പൂർത്തിയാക്കണം.'), ('V', 'V', 'ഇത് വഴി പണം വന്നാൽ ഓട്ടോമാറ്റിക് റസീപ്റ്റ് കസ്റ്റമർക്ക് ഉടൻ ലഭിക്കും.'), ('A', 'wide', 'എന്നാൽ ഇത് പെട്ടെന്ന് സെറ്റ് ചെയ്യണം.')],
 'ഡിജിറ്റൽ പേയ്മെന്റ്\nഎളുപ്പമാക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ കടയിലേക്ക് വാട്സാപ്പ് വഴി പേയ്മെന്റ് ലിങ്ക് അയക്കാൻ പേയ്മെന്റ് ഗേറ്റ്വേ സഹായിക്കും. കെവൈസി പൂർത്തിയാക്കിയാൽ കൃത്യമായ കണക്കുകൾ ലഭിക്കും. ഇത് എങ്ങനെ ബിസിനസ്സിൽ ഉപയോഗിക്കാം?',
 cap_en='Send payment links via WhatsApp using payment gateways for your shop in Kerala. Complete business KYC to simplify collections. Want to set this up?',
 cap_mg='Ningalude kadayilekk WhatsApp vazhi payment link ayakkan payment gateway sahayikkum. KYC poorthiyaakkayaal kaniyamaya kanakukal labhikkum. Ithu engane business-il upayogikkam?')

duo('bld060', 'service_business', 'B', 'office', 'ആര് പേ ചെയ്തു ആര് ചെയ്തില്ല\nഎങ്ങനെ ട്രാക്ക് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, സർവീസ് കഴിഞ്ഞ കസ്റ്റമേഴ്സിൽ ആര് പേ ചെയ്തു എന്ന് ട്രാക്ക് ചെയ്യാൻ വഴി ഉണ്ടോ?'), ('V', 'V', 'നേഹേ, ഡിജിറ്റൽ ഇൻവോയ്സ് സിസ്റ്റം വഴി ആര് പണം തന്നു, ആര് തന്നില്ല എന്ന് അറിയാം.'), ('A', 'A', 'ഇതിന് ലോഗിൻ ചെയ്തു തന്നെ നോക്കണമോ?'), ('V', 'wide', 'അതെ, ഡാഷ്ബോർഡിൽ പേയ്മെന്റ് സ്റ്റാറ്റസ് ലൈവ് ആയി കാണാൻ സാധിക്കും.'), ('V', 'V', 'പണം അടക്കാത്തവർക്ക് റിമൈൻഡറുകൾ അയക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഇനി പണത്തിന്റെ കണക്ക് തെറ്റില്ല.')],
 'പേയ്മെന്റുകൾ കൃത്യമായി\nട്രാക്ക് ചെയ്യൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസ്സിൽ ആര് പേയ്മെന്റ് തന്നു എന്ന് ട്രാക്ക് ചെയ്യാൻ സിസ്റ്റം ഉപയോഗിക്കാം. കുടിശ്ശികകൾ കൃത്യമായി തിരിച്ചറിയാം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് ഉണ്ടോ?',
 cap_en='Track who paid and who pending easily with digital invoices for service businesses in Kerala. Keep exact records always. Have you automated your billing?',
 cap_mg='Service business-il aaru payment thannu enn track cheyyaan system upayogikkam. Kudissikakal krithyamayi thirichariyaam. Ningalude business-il ithu undo?')

duo('bld061', 'wholesale', 'A', 'office', 'ജിഎസ്\u200cടി ഇൻവോയ്സ് ഓൺലൈനായി\nഎങ്ങനെ നൽകാം?', [('A', 'wide', 'രാഹുലേ, ഹോൾസെയിൽ കസ്റ്റമർമാർക്ക് ജിഎസ്\u200cടി ഇൻവോയ്സ് ഓൺലൈനായി എങ്ങനെ ഉണ്ടാക്കാം?'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ ബില്ലിംഗ് പോർട്ടലുകൾ വഴി ടാക്സ് വിവരങ്ങൾ ചേർത്ത് ബിൽ ഉണ്ടാക്കാം.'), ('A', 'A', 'ഇത് ഇമെയിൽ അല്ലെങ്കിൽ വാട്സാപ്പ് വഴി അയക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, പിഡിഎഫ് ആയി കസ്റ്റമർക്ക് നേരിട്ട് അയക്കാം.'), ('V', 'V', 'കസ്റ്റമർ യൂപിഐ വഴിയോ ലിങ്ക് വഴിയോ പേ ചെയ്യുമ്പോൾ സ്റ്റാറ്റസ് അപ്ഡേറ്റ് ആകും.'), ('A', 'wide', 'ഇത് ടാക്സ് കണക്കുകൾ ലളിതമാക്കും.')],
 'ഡിജിറ്റൽ ഇൻവോയ്സ്\nഉടൻ തുടങ്ങൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ജിഎസ്\u200cടി ഇൻവോയ്സുകൾ ഓൺലൈനായി ഉണ്ടാക്കി കസ്റ്റമർക്ക് അയക്കുന്നത് വളരെ ലളിതമാണ്. നികുതി കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാം. ഓൺലൈൻ ഇൻവോയ്സ് സിസ്റ്റം വേണമെന്നുണ്ടോ?',
 cap_en='Create GST invoices online for wholesale business in Kerala. Send PDF directly via WhatsApp or email. Ready to digitize your billing?',
 cap_mg='GST invoices online-ayi undakki customer-kku ayakkunnathu valare lalithamaan. Nikuthi kanakukal krithyamayi sookshikkam. Online invoice system venamennundo?')

duo('bld062', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ്സ് പേയ്മെന്റ്\nഎങ്ങനെ ട്രാക്ക് ചെയ്യാം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ്സിലെ പേയ്മെന്റുകൾ എങ്ങനെ നിരീക്ഷിക്കും?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ ഇൻവോയ്സും പേയ്മെന്റ് ഗേറ്റ്വേയും വഴി ലൈവ് ആയി അറിയാം.'), ('A', 'A', 'കസ്റ്റമർ പേ ചെയ്താൽ എനിക്ക് നോട്ടിഫിക്കേഷൻ വരുമോ?'), ('V', 'wide', 'അതെ, തുക അക്കൗണ്ടിൽ എത്തുമ്പോൾ ഓട്ടോമാറ്റിക് റസീപ്റ്റും വിവരങ്ങളും കാണാം.'), ('V', 'V', 'ആര് പണം തന്നു, ആര് തന്നില്ല എന്ന് എവിടെയിരുന്നും ട്രാക്ക് ചെയ്യാം.'), ('A', 'wide', 'എന്നാൽ നാട്ടിലെ മാനേജറോട് ഇത് ചെയ്യാൻ പറയാം.')],
 'ഈ വിവരം\nഷോപ്പുള്ള സുഹൃത്തിന് അയക്കൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='നാട്ടിലെ ബിസിനസ്സ് പേയ്മെന്റുകൾ ഗൾഫിലിരുന്നും ഓൺലൈനായി ട്രാക്ക് ചെയ്യാം. ഓട്ടോമാറ്റിക് റസീപ്റ്റുകളും ലൈവ് അപ്ഡേറ്റുകളും നേടൂ. ഈ വീഡിയോ കടയുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Track Kerala business payments remotely from Gulf using online billing portals. Get automatic receipts instantly. Share this video with a friend running a shop!',
 cap_mg='Naattile business payment-ukal Gulf-ilirunnum online-ayi track cheyyaam. Automatic receipt-ukalum live update-ukalum nedoo. Ee video kadayulla ningalude suhruthinnu ayachu kodukkoo.')

duo('bld063', 'shop_owner', 'A', 'teashop', 'ഡിജിറ്റൽ ഇൻവോയ്സിൽ\nജിഎസ്\u200cടി വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർക്ക് ഓൺലൈൻ ഇൻവോയ്സ് കൊടുക്കുമ്പോൾ ജിഎസ്\u200cടി നിർബന്ധമാണോ?'), ('V', 'V', 'അനൂ, ജിഎസ്\u200cടി രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ഇൻവോയ്സിൽ വിവരങ്ങൾ കാണിക്കണം.'), ('A', 'A', 'ഓൺലൈൻ ആയി അയക്കുമ്പോൾ പേയ്മെന്റ് ലിങ്കും ചേർക്കാമോ?'), ('V', 'wide', 'തീർച്ചയായും, പേയ്മെന്റ് ലിങ്ക് വഴി കസ്റ്റമർക്ക് നേരിട്ട് പണം അടക്കാം.'), ('V', 'V', 'ഇത് വഴി ആര് പേ ചെയ്തു എന്ന് ഓട്ടോമാറ്റിക്കായി ട്രാക്ക് ചെയ്യാം.'), ('A', 'wide', 'ഇത് ബില്ലിംഗ് വളരെ എളുപ്പമാക്കും.')],
 'ബില്ലിംഗ് സിസ്റ്റം\nസ്മാർട്ടാക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ഡിജിറ്റൽ ഇൻവോയ്സുകളിൽ ജിഎസ്\u200cടി വിവരങ്ങളും പേയ്മെന്റ് ലിങ്കുകളും ഉൾപ്പെടുത്താം. കൃത്യമായ കണക്കുകൾ സൂക്ഷിക്കാൻ ഇത് സഹായിക്കും. ബില്ലിംഗ് ഓൺലൈൻ ആക്കാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='Include GST details and payment links in digital invoices for your Kerala shop. Simplify daily billing tracking. Want to automate your invoicing?',
 cap_mg='Digital invoice-ukalil GST vivarangalum payment link-ukalum ulppetuthaam. Krithyamaya kanakukal sookshikkaan ith sahayikkum. Billing online aakkaan aagrahikkunnundo?')

