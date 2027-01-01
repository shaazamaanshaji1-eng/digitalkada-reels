# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmt256', 'new_business', 'A', 'canteen', '3 കാര്യം: വെബ്സൈറ്റും ഹോസ്റ്റിംഗും\nതുടങ്ങും മുൻപ് അറിയുക.', [('A', 'wide', 'അമലേ, 3 കാര്യം: വെബ്സൈറ്റും ഹോസ്റ്റിംഗും\nതുടങ്ങും മുൻപ് അറിയുക.'), ('V', 'V', 'ആതിരേ, ഡൊമെയ്ൻ എന്നാൽ വിലാസവും ഹോസ്റ്റിംഗ് എന്നാൽ സ്ഥളവുമാണ്.'), ('A', 'A', 'രണ്ടും രണ്ടു സ്ഥലത്തു നിന്നാണോ എടുക്കേണ്ടത്?'), ('V', 'wide', 'അങ്ങനെ നിർബന്ധമില്ല, എങ്കിലും രണ്ടും പ്രധാനമാണ്.'), ('V', 'V', 'ഇവയുടെ റിവ്യൂ തീയതികളും കൃത്യമായി നോക്കിവെക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി ശ്രദ്ധിക്കാം.')],
 'തുടങ്ങും മുൻപ്\nഇവ അറിഞ്ഞിരിക്കുക.', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റും ഹോസ്റ്റിംഗും തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ.',
 cap_en='Three key things to know about domain and hosting before starting your website.',
 cap_mg='Domain-um hosting-um thudangum munpu ariyendathaya moonu karyangal.')

