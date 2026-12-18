# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld073', 'shop_owner', 'A', 'canteen', 'ബില്ലുകൾ സൂക്ഷിക്കാൻ ഡിജിറ്റൽ വഴി', [('A', 'wide', 'അമലേ, കടയിലെ പേപ്പർ ബില്ലുകൾ സൂക്ഷിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ആതിരേ, എല്ലാം ഡിജിറ്റലായി മാറ്റുന്നതാണ് നല്ലത്.'), ('A', 'A', 'കസ്റ്റമർക്ക് പ്രിന്റ് കൊടുക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'ആവശ്യമെങ്കിൽ വാട്സാപ്പിൽ അയക്കാം.'), ('V', 'V', 'പേപ്പർ ചെലവ് പൂർണ്ണമായും കുറയ്ക്കാം.'), ('A', 'wide', 'ഇന്ന് തന്നെ ഇത് മാറ്റണം.')],
 'പേപ്പർ ഒഴിവാക്കൂ\nഡിജിറ്റൽ ബില്ലാക്കൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='കടയിലെ ബില്ലുകൾ ഡിജിറ്റലായി സൂക്ഷിക്കുന്നത് എങ്ങനെ എന്ന് നോക്കാം. പേപ്പർ ചെലവ് ഇതിലൂടെ കുറയ്ക്കാം.',
 cap_en='Switch to digital bills to save paper and time.',
 cap_mg='Kadayile bills digital aayi sookshikkunnathu engane ennu nokkaam.')

duo('bld074', 'freelancer', 'B', 'classroom', 'ക്ലയന്റുകൾക്ക് ഇൻവോയ്സ് അയക്കാൻ', [('A', 'wide', 'ആദർശേ, ക്ലയന്റുകൾക്ക് പെട്ടെന്ന് ഇൻവോയ്സ് അയക്കണം.'), ('V', 'V', 'നിമ്മീ, പ്രീ-സെറ്റ് ടെംപ്ലേറ്റുകൾ ഉപയോഗിക്കാം.'), ('A', 'A', 'ഓരോ തവണയും ടൈപ്പ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'ഇല്ല, വിവരങ്ങൾ ഓട്ടോമാറ്റിക് ആയി വരും.'), ('V', 'V', 'സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് നോക്കാം.')],
 'ഇൻവോയ്സ് അയക്കാൻ\nടെംപ്ലേറ്റുകൾ ഉപയോഗിക്കൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ക്ലയന്റുകൾക്ക് വേഗത്തിൽ ഇൻവോയ്സ് അയക്കാൻ ടെംപ്ലേറ്റുകൾ എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കാം.',
 cap_en='Learn how templates help send invoices to clients quickly.',
 cap_mg='Clients-ku fast aayi invoice ayakkaan templates upayogikkam.')

