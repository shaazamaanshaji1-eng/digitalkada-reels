# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld039', 'shop_owner', 'A', 'shop', 'ഡിജിറ്റൽ റസീപ്റ്റ് നൽകുന്നത് എന്തിന്?', [('A', 'wide', 'സുരേഷേ, പേപ്പർ ബില്ലുകൾ സൂക്ഷിക്കാൻ ബുദ്ധിമുട്ടാകാറുണ്ട്.'), ('V', 'V', 'ബിനൂ, ഇതിന് ഡിജിറ്റൽ വഴി ഉണ്ടോ?'), ('A', 'A', 'ഫോണിലേക്ക് നേരിട്ട് റസീപ്റ്റ് അയക്കാൻ സാധിക്കും.'), ('V', 'wide', 'കടയിലെ കാര്യങ്ങൾ കൂടുതൽ വേഗത്തിലാക്കാം.')],
 'ഡിജിറ്റൽ മാറ്റങ്ങൾ\nഎല്ലാവർക്കും നല്ലത്.', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ഡിജിറ്റൽ റസീപ്റ്റ് നൽകുന്നത് കൊണ്ടുള്ള ഗുണങ്ങൾ. പേപ്പർ ബില്ലുകൾ ഒഴിവാക്കി ഡിജിറ്റൽ ആകൂ. കട നടത്തുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why digital receipts are useful for modern shops. Send this to a shop owner friend.',
 cap_mg='Digital receipt nalkunnathu enthinu? Oru shop owner-inu ithu ayachhu kodukku.')

duo('bld040', 'service_business', 'A', 'office', 'ബില്ലിൽ ടാക്സ് ഡീറ്റെയിൽസ് വേണോ?', [('A', 'wide', 'രാഹുലേ, എല്ലാ കസ്റ്റമർക്കും ടാക്സ് ഇൻവോയ്സ് ആവശ്യമായി വരാറുണ്ട്.'), ('V', 'V', 'നേഹേ, ഇത് നിർബന്ധമാണോ?'), ('A', 'A', 'ബില്ലിംഗ് രീതിക്ക് അനുസരിച്ച് ഇത് മാറ്റം വരാം.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ ബില്ലിൽ ചേർക്കണം.')],
 'നിയമങ്ങൾ അറിഞ്ഞു\nവ്യാപാരം ചെയ്യുക.', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ബില്ലിൽ ടാക്സ് ഡീറ്റെയിൽസ് എങ്ങനെ ചേർക്കണം. കസ്റ്റമർക്ക് നൽകുന്ന ബില്ലുകൾ കൃത്യമാക്കുക. ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to add tax details in bills correctly. Send this to a business friend.',
 cap_mg='Bill-il tax details veno? Oru business friend-inu ithu ayachhu kodukku.')

