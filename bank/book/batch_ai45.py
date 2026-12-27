# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd191', 'salon', 'B', 'shop', 'സലൂൺ / tuition-നു slot booking', [('A', 'wide', 'സുരേഷേ, സലൂണിലോ ട്യൂഷൻ സെന്ററിലോ സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ നടപ്പിലാക്കാം?'), ('V', 'V', 'ബിനൂ, കസ്റ്റമർക്ക് താൽപ്പര്യമുള്ള സമയം ഓൺലൈനായി തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'ഡിവലപ്പർ അഡ്മിൻ ആക്സസ് കയ്യിൽ വെക്കുമോ?'), ('V', 'wide', 'അങ്ങനെ സംഭവിക്കാതിരിക്കാൻ ഡൊമെയ്ൻ കൺട്രോൾ നിങ്ങളുടെ പേരിൽ തന്നെ വാങ്ങണം.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ ഇത് ഉറപ്പാക്കുന്നത് ഭാവിയിൽ തടസ്സങ്ങൾ ഒഴിവാക്കും.'), ('A', 'wide', 'ഈ വിവരം വളരെ ഉപകാരപ്രദമാണ്.')],
 'ഡൊമെയ്ൻ ആക്സസ്\nഎപ്പോഴും നിങ്ങളുടെ കയ്യിൽ', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂൺ അല്ലെങ്കിൽ ട്യൂഷൻ സെന്ററുകളിൽ സ്ലോട്ട് ബുക്കിംഗ് നടപ്പിലാക്കുമ്പോൾ ഡൊമെയ്ൻ ആക്സസിനെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ടത്. ഇത് സേവ് ചെയ്യൂ.',
 cap_en='Important things to know about domain access when setting up slot bookings for salons or tuition centers. Save this.',
 cap_mg='Saloon allengil tuition centarukalil slot booking nadappilaakkumbol domain accessinekkurichu arinjirikkendathu. Ithu save cheyoo.')
