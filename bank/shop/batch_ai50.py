# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd217', 'handmade_seller', 'A', 'home', 'ഡൊമെയ്ൻ പേര് സ്വന്തം പേരിൽ വേണോ?', [('A', 'wide', 'അരുണേ, ഹാൻഡ്മേഡ് ബിസിനസിന് ഡെവലപ്പർ സ്വന്തം ഇമെയിലിൽ ഡൊമെയ്ൻ എടുത്താൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും! ഡൊമെയ്ൻ ഉടമസ്ഥാവകാശം എപ്പോഴും നിങ്ങളുടെ ഇമെയിലിൽ തന്നെയായിരിക്കണം.'), ('A', 'A', 'അത് മാറ്റാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പിന്നീട് ആക്സസ് കിട്ടാൻ പ്രയാസമാകും. അഡ്മിൻ കൺട്രോൾ പൂർണ്ണമായും നിങ്ങൾക്ക് വേണം.'), ('V', 'V', 'നിങ്ങളുടെ സ്വന്തം ഐഡിയിൽ തന്നെ ഡൊമെയ്നും ഹോസ്റ്റിംഗും വാങ്ങാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ എന്റെ പേരിലേക്ക് മാറ്റാം.')],
 'ഡൊമെയ്ൻ നിങ്ങളുടെ പേരിൽ\nനിയന്ത്രണം സ്വന്തം കയ്യിൽ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഡൊമെയ്ൻ പേര് സ്വന്തം ഇമെയിൽ ഐഡിയിൽ തന്നെ വാങ്ങാൻ ശ്രദ്ധിക്കണം. ഡെവലപ്പർമാരുടെ പേരിലായാൽ അഡ്മിൻ ആക്സസ് നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്. ഈ കാര്യം ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='Always make sure to register your website domain name using your own email address. Avoid letting third parties hold full control of your domain control panel. Have you secured your domain access?',
 cap_mg='Website thudangumbol domain name swantham email id-yil thanne vaangaan sradhikkanam. Developer-maarude perilaayaal admin access nashtappataan saadhyathayundu. Ee kaaryam sradhichirunno?')

duo('spd219', 'spices_export', 'B', 'office', 'ഓൺലൈൻ വിൽപനയ്ക്ക് റിട്ടേൺ പോളിസി വേണോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സ്പൈസസ് എക്സ്പോർട്ട് സൈറ്റിൽ റിട്ടേൺ പോളിസി കൊടുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അംഗീകാരം കിട്ടാനും ഉപഭോക്താക്കൾക്ക് വിശ്വാസം വരാനും വേണം.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ എഴുതണം?'), ('V', 'wide', 'സാധനങ്ങൾ കേടുവന്നാൽ എങ്ങനെ തിരികെ എടുക്കും, തുക എപ്പോൾ നൽകും എന്ന് വ്യക്തമാക്കണം.'), ('V', 'V', 'കൃത്യമായ പോളിസി ഉണ്ടെങ്കിൽ നിയമപരമായ തർക്കങ്ങളും ഒഴിവാക്കാം.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ കൃത്യമായ പോളിസി എഴുതി ചേർക്കാം.')],
 'കൃത്യമായ പോളിസി\nഉപഭോക്തൃ വിശ്വാസം', topics.CTAS['shop'][0], theme='new',
 cap_ml='സ്വന്തം വെബ്സൈറ്റിൽ തെളിഞ്ഞ റിട്ടേൺ പോളിസിയും റീഫണ്ട് വ്യവസ്ഥകളും നൽകുന്നത് ഉപഭോക്താക്കളുടെ വിശ്വാസം കൂട്ടും. പേയ്മെന്റ് അപ്രൂവലിനും ഇത് ആവശ്യമാണ്. നിങ്ങളുടെ സൈറ്റിൽ റിട്ടേൺ പോളിസി ഉണ്ടോ?',
 cap_en='Having a clear return and refund policy builds buyer trust and is essential for payment gateway approvals. Have you published clear store policies on your website?',
 cap_mg='Swantham website-il thelinja return policy-um refund vyavasthakalum nalkunnathu customer-maarude vishvaasam koattum. Payment approval-num ithu aavashyamaanu. Ningalude site-il return policy undo?')
