# pwa: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd066', 'service_business', 'A', 'office', 'നെറ്റ് ഓഫായാലും പേജ് ഓപ്പൺ ആകുമോ?', [('A', 'wide', 'രാഹുലേ, സർവീസ് വിവരങ്ങൾ നെറ്റ് ഇല്ലെങ്കിലും കസ്റ്റമർക്ക് കാണാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പിഡബ്ല്യുഎ സാങ്കേതികവിദ്യ ഉണ്ടെങ്കിൽ കുറച്ചു ഭാഗങ്ങൾ ഓഫ്\u200cലൈനായി കാണാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് സാധിക്കുന്നത്?'), ('V', 'wide', 'ആദ്യം ഓപ്പൺ ചെയ്യുമ്പോൾ ഡാറ്റ ഫോണിൽ സേവ് ആകുന്നത് കൊണ്ടാണ് ഇത്.'), ('V', 'V', 'കസ്റ്റമർക്ക് ഇന്റർനെറ്റ് റേഞ്ച് കുറവുള്ളപ്പോഴും അടിസ്ഥാന വിവരങ്ങൾ കിട്ടും.'), ('A', 'A', 'സർവീസ് ബിസിനസിന് ഇത് വളരെ ഉപകാരമാണല്ലോ.'), ('V', 'wide', 'സ്റ്റോറേജ് വളരെ കുറച്ച് മാത്രമേ ഫോണിൽ ഉപയോഗിക്കൂ.'), ('A', 'wide', 'ഇനി സർവീസ് സൈറ്റ് മാറ്റുമ്പോൾ ഇത് ആലോചിക്കാം.')],
 'ഇന്റർനെറ്റ് ഇല്ലെങ്കിലും\nവിവരങ്ങൾ ലഭ്യമാകും', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ കുറവാണെങ്കിലും വെബ്സൈറ്റ് വിവരങ്ങൾ ലഭ്യമാക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. ഉപഭോക്താക്കൾക്ക് വിവരങ്ങൾ എളുപ്പത്തിൽ കിട്ടാൻ ഇത് വഴിയൊരുക്കുന്നു. സർവീസ് ബിസിനസ് ചെയ്യൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='PWAs can load basic service information even when offline. Send this to a friend who runs a service business in Kerala.',
 cap_mg='Internet connection kuravaanengilum website vivarangal labhyamaakkaan PWA sahaayikkum. Service business cheyyunna koottukaaranu idhu ayachu kodukkoo.')

duo('pwd067', 'institute', 'B', 'classroom', 'വെബ്സൈറ്റ് മാത്രം മതിയോ ആപ്പ് ചെയ്യണോ?', [('A', 'wide', 'ആദർശേ, ഇൻസ്റ്റിറ്റ്യൂട്ടിനായി മൊബൈൽ ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ?'), ('V', 'V', 'നിമ്മീ, ഫോണിലെ ക്യാമറയും ഹെവി ഫീച്ചറുകളും വേണമെങ്കിൽ ആപ്പ് വേണം.'), ('A', 'A', 'സാധാരണ പാഠഭാഗങ്ങളും വാർത്തകളും നൽകാൻ ഏതാണ് നല്ലത്?'), ('V', 'wide', 'ലളിതമായ ആവശ്യങ്ങൾക്ക് പിഡബ്ല്യുഎ തന്നെയാണ് ഏറ്റവും അനുയോജ്യം.'), ('V', 'V', 'അപ്\u200cഡേറ്റുകൾ നടത്തുമ്പോൾ ഉപഭോക്താവ് പ്ലേ സ്റ്റോറിൽ നിന്ന് വീണ്ടും ഡൗൺലോഡ് ചെയ്യേണ്ടതില്ല.'), ('A', 'A', 'അത് വലിയൊരു കാര്യമാണല്ലോ.'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ്സ് ആവശ്യങ്ങൾ എന്തൊക്കെയാണെന്ന് തിരിച്ചറിഞ്ഞ് വേണം തിരഞ്ഞെടുക്കാൻ.'), ('A', 'wide', 'ഞങ്ങളുടെ ആവശ്യമനുസരിച്ച് പ്ലാൻ ചെയ്യാം.')],
 'ആവശ്യമറിഞ്ഞ് മാത്രം\nസിസ്റ്റം തിരഞ്ഞെടുക്കൂ', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ബിസിനസ്സിന് വലിയ ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ മതിയോ എന്നത് നിങ്ങളുടെ ആവശ്യങ്ങളെ ആശ്രയിച്ചിരിക്കും. അപ്\u200cഡേഷനുകൾ എളുപ്പത്തിൽ ലഭ്യമാക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് അനുയോജ്യം?',
 cap_en='Decide whether your institute needs a native app or a simple PWA based on required features. Update easily without store approvals. Need help deciding?',
 cap_mg='Business-nu app venamo PWA mathiyo ennath aavasyangalkk anusarichu theerumaanikkaam. Ningalude business-nu edhaanu nalladhu?')
