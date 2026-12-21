# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd229', 'spices_export', 'B', 'canteen', 'ഡൊമൈൻ പേര് ഡെവലപ്പർ വാങ്ങിയാൽ?', [('A', 'wide', 'അമലേ, വെബ്സൈറ്റിന്റെ ഡൊമൈൻ ഡെവലപ്പർ സ്വന്തം പേരിലാണോ വാങ്ങേണ്ടത്?'), ('V', 'V', 'ആതിരേ, ഒരിക്കലുമല്ല, ബിസിനസ് ഉടമയുടെ സ്വന്തം ഇമെയിൽ ഐഡി ഉപയോഗിച്ച് വേണം വാങ്ങാൻ.'), ('A', 'A', 'അല്ലെങ്കിൽ എന്ത് പ്രശ്നമാണ് വരിക?'), ('V', 'wide', 'പിന്നീട് അഡ്മിൻ ആക്സസ് കിട്ടാനും സൈറ്റ് മാറ്റാനും വലിയ ബുദ്ധിമുട്ടാകും.'), ('V', 'V', 'സൈറ്റിന്റെ നിയന്ത്രണം എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ തന്നെ ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'എന്റെ സ്വന്തം ഇമെയിലിൽ തന്നെ ഡൊമൈൻ രജിസ്റ്റർ ചെയ്യാം.')],
 'ഡൊമൈൻ നിങ്ങളുടെ പേരിലാക്കൂ\nനിയന്ത്രണം കയ്യിൽ വെക്കൂ.', topics.CTAS['shop'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മിക്കുമ്പോൾ ഡൊമൈൻ ഐഡിയും അഡ്മിൻ ആക്സസും നിങ്ങളുടെ സ്വന്തം പേരിലാണെന്ന് ഉറപ്പുവരുത്തുക. ബിസിനസ് സുരക്ഷ ഉറപ്പാക്കൂ. സംശയങ്ങൾക്ക് ബയോ കാണൂ.',
 cap_en='Always buy your business domain name using your own email address to maintain full ownership. Check our bio to learn more.',
 cap_mg='Website domain eppozhum swantham email-il vaangan shradhikkuka. Kooduthal ariyan bio nokkoo.')

duo('spd230', 'nri_seller', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് ഓൺലൈൻ കട നടത്തുമ്പോൾ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഓൺലൈൻ വിൽപന നിയന്ത്രിക്കാൻ എന്ത് വേണം?'), ('V', 'V', 'ഷഹാനേ, ദിവസേനയുള്ള ഓർഡറുകളും സ്റ്റോക്കും നോക്കാൻ നാട്ടിൽ ഒരാളെ ചുമതലപ്പെടുത്തണം.'), ('A', 'A', 'വെബ്സൈറ്റ് മാത്രം ഉണ്ടാക്കിയാൽ പോരേ?'), ('V', 'wide', 'ഡെലിവറി ചെയ്യാനും ഓർഡർ പാക്ക് ചെയ്യാനും കൃത്യമായ ആളുകൾ വേണം.'), ('V', 'V', 'ആര് എന്ത് ചെയ്യുന്നു എന്ന് വ്യക്തമായ പ്ലാൻ ആദ്യം ഉണ്ടാക്കണം.'), ('A', 'wide', 'നാട്ടിലെ ടീമുമായി സംസാരിച്ച് ചുമതലകൾ വേഗം തീരുമാനിക്കാം.')],
 'കൃത്യമായ ടീം പ്ലാൻ\nബിസിനസ് വിജയമാക്കും.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='പ്രവാസി ബിസിനസുകാർക്ക് നാട്ടിലെ ഓൺലൈൻ വിൽപന നിയന്ത്രിക്കാൻ കൃത്യമായ ഡെയ്\u200cലി മാനേജ്\u200cമെന്റ് പ്ലാൻ വേണം. നിങ്ങളുടെ ചോദ്യങ്ങൾ ഇവിടെ കുറിക്കൂ?',
 cap_en='Managing an online store from abroad needs a strong local daily order and inventory workflow. Do you have a plan for daily operations?',
 cap_mg='Gult-il irunnu naattile online store nadathaan sthiram aalukal venam. Ningalude doubt comment cheyyoo?')
