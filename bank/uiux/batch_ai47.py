# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd232', 'nri_business', 'A', 'gulfoffice', 'ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ താമസമോ?', [('A', 'wide', 'ആസിഫേ, ഓൺലൈൻ ഷോപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ മാറ്റങ്ങൾ വരുത്താൻ താമസം വരുന്നത് എന്തുകൊണ്ടാണ്?'), ('V', 'V', 'ഷഹാനേ, നേരത്തെ ഡിസൈൻ പ്രോട്ടോടൈപ്പ് ഉണ്ടാക്കി ടെസ്റ്റ് ചെയ്യാത്തതുകൊണ്ടാണ് അങ്ങനെ സംഭവിക്കുന്നത്.'), ('A', 'A', 'നേരത്തെ ടെസ്റ്റ് ചെയ്താൽ മാറ്റങ്ങൾ എളുപ്പമാകുമോ?'), ('V', 'wide', 'തീർച്ചയായും. ഫിഗ്മ പോലെ ക്ലിക്ക് ചെയ്യാവുന്ന മോഡലുകൾ ആദ്യമേ ഉണ്ടാക്കിയാൽ മാറ്റങ്ങൾ എളുപ്പമാണ്.'), ('V', 'V', 'ചെറിയ ഫോണുകളിലും ലേഔട്ട് വ്യക്തമാണോ എന്ന് ആദ്യം തന്നെ പരിശോധിച്ച് ഉറപ്പാക്കാം.'), ('A', 'wide', 'ഇനി ഡിസൈൻ ഘട്ടത്തിൽ തന്നെ എല്ലാം കൃത്യമായി നോക്കാം.')],
 'ഡിസൈൻ ആദ്യമേ പരിശോധിക്കൂ\nപിന്നീടുള്ള താമസം ഒഴിവാക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പുകളും ആപ്പുകളും നിർമ്മിക്കുമ്പോൾ ഡിസൈൻ മാറ്റങ്ങൾ എളുപ്പമാക്കാൻ പ്രോട്ടോടൈപ്പ് സഹായിക്കും. ഫോണുകളിൽ വ്യക്തമായി കാണുന്നുണ്ടെന്ന് ഉറപ്പാക്കാം. ഗൾഫിലുള്ള ബിസിനസ്സ് സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Testing prototypes early avoids delay in making design changes for your online shop or app. Ensure readable text and clear layouts. Send this to a business owner in the Gulf.',
 cap_mg='Online shop-kalum app-kalum nirmikkumbol design maattangal eluppamaakkaan prototype sahaayikkum. Phonukalil vyakthamaayi kaanunnundennu urappaakkaam. Gulf-ilulla business suhruthukkaleykku ithu ayachukodukkoo.')
