# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd210', 'restaurant', 'B', 'cafe', 'റെസ്റ്റോറന്റ് മെനു കാണാൻ\nനെറ്റ് നിർബന്ധമാണോ?', [('A', 'wide', 'റോഷാ, നമ്മുടെ കഫേയിൽ നെറ്റ് ഇല്ലാത്തപ്പോഴും മെനു കാണാൻ എന്തെങ്കിലും വഴിയുണ്ടോ?'), ('V', 'V', 'ആൽവിനേ, പിഡബ്ല്യുഎ ഉണ്ടെങ്കിൽ ഓഫ്\u200cലൈനായി വിവരങ്ങൾ കാണിക്കാൻ സാധിക്കും.'), ('A', 'A', 'വെബ്സൈറ്റ് ഒക്കെ ഇന്റർനെറ്റ് ഇല്ലാതെ പ്രവർത്തിക്കുമോ?'), ('V', 'wide', 'നേരത്തെ തുറന്ന പേജുകൾ ഫോണിലെ മെമ്മറിയിൽ ഇത് സൂക്ഷിച്ചു വെക്കും.'), ('V', 'V', 'സിഗ്നൽ കുറവുള്ള സ്ഥലത്തും ഇത് പെട്ടെന്ന് ലോഡ് ആകാൻ സഹായിക്കും.'), ('A', 'wide', 'കസ്റ്റമർക്ക് ബുദ്ധിമുട്ടില്ലാതെ ഓർഡർ ചെയ്യാൻ ഇത് നല്ലതാണല്ലേ.')],
 'ഇന്റർനെറ്റ് കുറവാണെങ്കിലും\nനിങ്ങളുടെ ബിസിനസ് നിലയ്ക്കില്ല', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='റെസ്റ്റോറന്റുകളിലും കഫേകളിലും ഇന്റർനെറ്റ് ഇല്ലാതെ തന്നെ മെനുവും വിവരങ്ങളും കാണിക്കാൻ പിഡബ്ല്യുഎ സഹായിക്കുന്നു. കസ്റ്റമർ എക്സ്പീരിയൻസ് മെച്ചപ്പെടുത്താൻ ഈ സാങ്കേതികവിദ്യ എങ്ങനെ ഉപയോഗിക്കാം?',
 cap_en='Show your restaurant menu even without internet using PWA. Improve customer experience by making your website work offline. Learn more.',
 cap_mg='Internet illenkilum menu kaanikkan PWA sahayikkum. Restaurant business-il ithu engane upayogikkam ennariyamo?')

duo('pwd212', 'institute', 'A', 'classroom', 'ഒരു കോഡ് മതി\nഫോണിലും കമ്പ്യൂട്ടറിലും കിട്ടാൻ?', [('A', 'wide', 'ആദർശേ, നമ്മുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് ആപ്പും വെബ്സൈറ്റും വേറെ വേറെ ചെയ്യണോ?'), ('V', 'V', 'നിമ്മീ, വേണ്ട, ഒരു പിഡബ്ല്യുഎ ചെയ്താൽ എല്ലാ ഡിവൈസിലും അത് നടക്കും.'), ('A', 'A', 'ഫോണിൽ ആപ്പായും ലാപ്ടോപ്പിൽ വെബ്സൈറ്റായും വരുമോ?'), ('V', 'wide', 'അതെ, സ്ക്രീൻ സൈസ് അനുസരിച്ച് അത് തനിയെ അഡ്ജസ്റ്റ് ആകും.'), ('V', 'V', 'മെയിന്റനൻസ് നോക്കുമ്പോൾ ഇത് വളരെ ലാഭകരമായ ഒരു രീതിയാണ്.'), ('A', 'wide', 'അപ്ഡേറ്റ് ചെയ്യുമ്പോൾ എല്ലാത്തിലും ഒരുമിച്ച് മാറിക്കോളുമല്ലോ.')],
 'ഒറ്റ തവണ നിർമ്മിച്ചാൽ\nഎല്ലാ സ്ക്രീനിലും ലഭ്യമാക്കാം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഫോണിനും കമ്പ്യൂട്ടറിനും വേണ്ടി പ്രത്യേകം പണം മുടക്കാതെ തന്നെ പിഡബ്ല്യുഎ വഴി രണ്ടും സാധ്യമാക്കാം. വിദ്യാഭ്യാസ സ്ഥാപനങ്ങൾക്കും ഓൺലൈൻ ഷോപ്പുകൾക്കും ഇത് എങ്ങനെ പ്രയോജനപ്പെടും എന്ന് നോക്കാം.',
 cap_en='One build for all devices. Save on maintenance costs by choosing PWA for your business. Works seamlessly on both mobile and desktop.',
 cap_mg='Phone-ilum computer-ilum orepole work cheyyunna PWA. Business maintenance cost kuraykkan ithu sahayikkum.')
