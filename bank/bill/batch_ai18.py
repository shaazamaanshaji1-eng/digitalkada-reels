# bill: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld080', 'shop_owner', 'B', 'teashop', 'ബില്ലിൽ ടാക്സ് ഡീറ്റെയിൽസ്\nനിർബന്ധമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈനായി അയക്കുന്ന ബില്ലിൽ ടാക്സ് കാര്യങ്ങൾ കൃത്യമായി വേണോ?'), ('V', 'V', 'അനൂ, നിങ്ങൾ ജിഎസ്\u200cടി രജിസ്റ്റർ ചെയ്ത ബിസിനസ്സ് ആണെങ്കിൽ തീർച്ചയായും വേണം.'), ('A', 'A', 'എല്ലാ ബില്ലിലും ഇത് മാറ്റിക്കൊണ്ടിരിക്കാൻ പ്രയാസമല്ലേ?'), ('V', 'wide', 'ഒരിക്കലല്ല, സോഫ്റ്റ്\u200cവെയറിൽ സെറ്റ് ചെയ്താൽ എല്ലാ ബില്ലിലും ഇത് താനേ വരും.'), ('V', 'V', 'ഓരോ ഐറ്റത്തിനും എത്ര ശതമാനം ടാക്സ് എന്ന് കൃത്യമായി ബില്ലിൽ കാണിക്കണം.'), ('A', 'wide', 'ക്ലയന്റുകൾക്ക് കൃത്യമായ കണക്ക് നൽകാൻ ഇത് സഹായിക്കുമല്ലോ.')],
 'പുതിയ ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഓൺലൈൻ ബില്ലുകളിൽ ടാക്സ് വിവരങ്ങൾ കൃത്യമായി ഉൾപ്പെടുത്തുന്നുണ്ടോ? ജിഎസ്\u200cടി നിയമങ്ങൾ പാലിക്കാൻ ഡിജിറ്റൽ ബില്ലിംഗ് സഹായിക്കും. ഈ വിവരം പുതിയ കട തുടങ്ങുന്നവർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Are you including accurate tax details in your online bills? Digital billing helps you follow GST rules. Send this to someone starting a new shop.',
 cap_mg='Ningalude online billukalil tax vivarangal krithyamayi ulppeduthunnundo? GST niyamangal palikkan digital billing sahayikkum. Ee vivaram puthiya kada thudangunnavarkku share cheyyu.')

