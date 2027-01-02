# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld227', 'shop_owner', 'B', 'teashop', 'ഓൺലൈൻ ബില്ലിംഗ് സിസ്റ്റം എന്തിന്?', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈൻ ബില്ലിംഗ് സിസ്റ്റം എന്തിന്?'), ('V', 'V', 'അനൂ, കടയിലെ കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഇത് വേണം.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് സഹായിക്കുന്നത്?'), ('V', 'wide', 'പേയ്മെന്റുകൾ ട്രാക്ക് ചെയ്യാനും ബില്ലുകൾ നൽകാനും എളുപ്പമാകും.'), ('V', 'V', 'കണക്കുകളിൽ തെറ്റുകൾ വരുന്നത് ഒഴിവാക്കാം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ പരിശോധിക്കാം.')],
 'ബില്ലിംഗ് എളുപ്പമാക്കൂ\nകണക്കുകൾ സൂക്ഷിക്കൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ഓൺലൈൻ ബില്ലിംഗ് സിസ്റ്റം എന്തിനാണ് ഉപയോഗിക്കുന്നത് എന്ന് നോക്കൂ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആർക്കെങ്കിലും ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='See why online billing systems are used. Send this to someone starting a new business.',
 cap_mg='Online billing system enthinaanu upayogikkunnathu enn nokku. Send this to a friend starting a shop.')

