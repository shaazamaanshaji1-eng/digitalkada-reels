# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd142', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസിന് ഡൊമെയ്ൻ വേണോ?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ബിസിനസിന് ഡൊമെയ്ൻ വേണോ?'), ('V', 'V', 'ഷഹാനേ, ഓൺലൈൻ സാന്നിധ്യത്തിന് ഡൊമെയ്ൻ അത്യാവശ്യമാണ്.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് സഹായിക്കുന്നത്?'), ('V', 'wide', 'ഉപഭോക്താക്കൾക്ക് നിങ്ങളെ വേഗം കണ്ടെത്താം.'), ('V', 'V', 'സ്ഥാപനത്തിന്റെ പേര് വ്യക്തമായി കാണിക്കാം.'), ('A', 'wide', 'ഞാൻ ഒരു ഡൊമെയ്ൻ എടുക്കാം.')],
 'ഓൺലൈൻ വളർച്ചയ്ക്ക്\nസ്വന്തം ഡൊമെയ്ൻ വേണം', topics.CTAS['care'][0], theme='crm',
 cap_ml='നാട്ടിലെ ബിസിനസിനായി സ്വന്തമായി ഒരു ഡൊമെയ്ൻ എടുക്കുന്നത് ഓൺലൈൻ വളർച്ചയ്ക്ക് സഹായിക്കും. ഈ വിവരം ഒരു കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Getting a domain for your local business helps online growth. Send this to a friend who needs it.',
 cap_mg='Naattile businessinayi swanthamayi oru domain edukkunnathu online valarchakku sahayikkum. Ithu oru koottukaranu ayachu kodukku.')
