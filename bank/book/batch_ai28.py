# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd122', 'consultant', 'B', 'office', 'ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് എങ്ങനെയാണ് പ്രയോജനപ്പെടുന്നത്?'), ('V', 'V', 'നേഹേ, ആളുകൾക്ക് അവരുടെ സൗകര്യപ്രദമായ സ്ലോട്ട് സ്വയം തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'പിന്നെ നമ്മൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'സ്റ്റാഫ് കലണ്ടറും സ്ലോട്ട് നീളവും കൃത്യമായി സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'ഓരോ പ്രൊജക്റ്റിനും ഇതിന്റെ ഘടന വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('A', 'wide', 'തുടങ്ങും മുൻപ് ഇത് മനസ്സിലാക്കണം.')],
 'സ്വയം സ്ലോട്ട് തിരഞ്ഞെടുത്ത്\nകൃത്യതയോടെ മുന്നോട്ട് പോകാം', topics.CTAS['book'][0], theme='new',
 cap_ml='കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് എങ്ങനെയാണ് പ്രയോജനപ്പെടുന്നത്? ആളുകൾക്ക് സ്ലോട്ട് തിരഞ്ഞെടുക്കാം.',
 cap_en='How is online booking useful for a consultant? People can pick their own slots.',
 cap_mg='Consultant-nu online booking engane yan prayojanappadunnathu? Aalkarukalukku slot theredukkam.')

duo('bkd124', 'salon', 'B', 'shop', 'സലൂണിൽ ഫോൺ വഴി ബുക്കിംഗ്?', [('A', 'wide', 'സുരേഷേ, സലൂണിൽ ഫോൺ വഴി ബുക്കിംഗ് എടുത്തു മടുത്ത സുഹൃത്തുണ്ടോ?'), ('V', 'V', 'ബിനൂ, അതെ, ഒരുപാടുപേർ ഈ ബുദ്ധിമുട്ട് അനുഭവിക്കുന്നുണ്ട്.'), ('A', 'A', 'ഇതിന് എന്ത് പരിഹാരമാണുള്ളത്?'), ('V', 'wide', 'ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം വഴി കസ്റ്റമേഴ്സിന് നേരിട്ട് സ്ലോട്ട് ബുക്ക് ചെയ്യാം.'), ('V', 'V', 'ഇതുവഴി ഫോൺ കോളുകളുടെ തിരക്ക് ഒഴിവാക്കാം.'), ('A', 'wide', 'ഈ വിവരം എന്റെ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ സലൂൺ തുടങ്ങുന്ന\nഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂണിൽ ഫോൺ വഴി ബുക്കിംഗ് എടുത്തു മടുത്ത സുഹൃത്തുണ്ടോ? ഓൺലൈൻ സിസ്റ്റം പരിചയപ്പെടുത്തൂ.',
 cap_en='Is there a friend tired of taking phone bookings at the salon? Send this to them.',
 cap_mg='Salon-il phone vazhi booking eduthu madutha suhruthundo? Ee reel aniyachu kodukku.')

