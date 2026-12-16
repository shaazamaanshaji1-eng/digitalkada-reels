# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd058', 'startup', 'B', 'office', 'ഭാരമുള്ള ആപ്പുകൾ ഒഴിവാക്കാൻ ഈ വഴി', [('A', 'wide', 'രാഹുലേ, ഫോൺ മെമ്മറി ഫുൾ ആകുന്നത് തടയാമോ?'), ('V', 'V', 'നേഹേ, ആപ്പ് ഡൗൺലോഡ് ചെയ്യുന്നത് ഒഴിവാക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ്?'), ('V', 'wide', 'ബ്രൗസറിൽ നിന്ന് തന്നെ ഉപയോഗിക്കാം.'), ('V', 'V', 'ഫോണിൽ കൂടുതൽ സ്ഥലം എടുക്കില്ല.'), ('A', 'wide', 'ഇത് എല്ലാവർക്കും ഉപകാരപ്പെടുമല്ലോ.')],
 'ഫോണിൽ സ്ഥലം കളയാതെ\nഎളുപ്പത്തിൽ ഉപയോഗിക്കാം ഈ വഴി', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഫോൺ മെമ്മറി കൂടുതൽ എടുക്കാതെ ബ്രൗസറിൽ നിന്ന് തന്നെ ഉപയോഗിക്കാൻ ഈ വഴി നോക്കൂ. ഈ വിവരം സ്വന്തമായി കട നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Use this without taking up much phone storage. Send this to a friend starting a shop.',
 cap_mg='Phone memory kooduthal edukkathe browser-il ninnu thanne upayogikkan ithu nokku. ee vivaram swanthamayi kada nadathunna suhruthinu ayachu kodukku.')

