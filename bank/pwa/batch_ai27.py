# pwa: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd105', 'small_shop', 'B', 'shop', 'പുതിയ കട തുടങ്ങുന്നവർക്ക്\nഏതാണ് നല്ലത്?', [('A', 'wide', 'സുരേഷേ, പുതിയ കട തുടങ്ങുമ്പോൾ ആപ്പ് ചെയ്യുന്നത് ലാഭകരമാണോ?'), ('V', 'V', 'ബിനൂ, തുടക്കത്തിൽ ഒരു പിഡബ്ല്യുഎ ചെയ്യുന്നതാകും പലപ്പോഴും ബുദ്ധി.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'കസ്റ്റമർക്ക് ആപ്പ് ഡൗൺലോഡ് ചെയ്യാതെ തന്നെ ലിങ്ക് വഴി ഉപയോഗിക്കാം.'), ('V', 'V', 'സ്റ്റോർ അപ്രൂവൽ കാത്തുനിൽക്കാതെ പെട്ടെന്ന് ലൈവ് ആകുകയും ചെയ്യാം.'), ('A', 'wide', 'പുതിയ സംരംഭം തുടങ്ങുന്നവർക്ക് ഇത് വലിയ ഉപകാരമായിരിക്കും.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പുതിയ സംരംഭകർക്ക് ഏറ്റവും അനുയോജ്യമായ ആപ്പ് ടൈപ്പ് ഏതാണ്? പിഡബ്ല്യുഎ തിരഞ്ഞെടുക്കുന്നതിന്റെ ഗുണങ്ങൾ കാണൂ. ഈ വീഡിയോ പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Starting a new business? Learn why PWA might be the best choice for you. Send this to a friend who is starting a shop.',
 cap_mg='Puthiya business thudangunnvarkku PWA engane upakaarapredum? Ithu puthiya shop thudangunna koottukaaranu ayachu kodukkuka.')
