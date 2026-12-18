# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd193', 'handmade_seller', 'A', 'teashop', 'ഓർഡറുകൾ ദിവസവും ആര്\nമാനേജ് ചെയ്യും എന്ന് ചിന്തിച്ചോ?', [('A', 'wide', 'വിഷ്ണൂ, ഓൺലൈൻ ഷോപ്പ് ഉണ്ടാക്കിയാൽ മാത്രം മതിയോ വിൽപന നടക്കാൻ?'), ('V', 'V', 'അനൂ, പോരാ. ദിവസവും വരുന്ന ഓർഡറുകൾ പ്രോസസ്സ് ചെയ്യാനും സ്റ്റോക്ക് നോക്കാനും ഒരാൾ വേണം.'), ('A', 'A', 'അത് വെബ്സൈറ്റ് തന്നെ ചെയ്യില്ലേ?'), ('V', 'wide', 'സിസ്റ്റം ഓർഡർ എടുക്കും, പക്ഷെ പാക്കിംഗും കൊറിയർ ഏൽപ്പിക്കുന്നതും കൃത്യമായി നടക്കണം.'), ('V', 'V', 'കസ്റ്റമർക്ക് കൃത്യസമയത്ത് സാധനങ്ങൾ കിട്ടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുന്നത് ബിസിനസ്സിന്റെ വിശ്വാസ്യത കൂട്ടും.'), ('A', 'wide', 'ഓപ്പറേഷൻസ് സൈഡും കൃത്യമായി പ്ലാൻ ചെയ്യണം എന്നർത്ഥം.')],
 'ഓർഡർ മാനേജ്മെന്റ് ബിസിനസ്\nവിജയത്തിന് പ്രധാനം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഒരു ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ വെബ്സൈറ്റ് മാത്രം പോരാ, അത് മാനേജ് ചെയ്യാനുള്ള പ്ലാൻ കൂടി വേണം. അയച്ചു കൊടുക്കൂ ഈ വീഡിയോ.',
 cap_en='Running an online shop requires more than just a website. You need a solid plan for order management. Send this to a friend.',
 cap_mg='Online shop thudangum munpu ithu koodi orthu vekkuka. Order manage cheyyan ulla plan undo? Share this video.')

