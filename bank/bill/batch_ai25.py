# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld115', 'shop_owner', 'A', 'shop', 'കടയിലെ ബില്ലിംഗ് മാറ്റാൻ എന്താണ് വഴി?', [('A', 'wide', 'സുരേഷേ, കടയിലെ പേപ്പർ ബില്ലുകൾ ഒഴിവാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ഡിജിറ്റൽ ഇൻവോയ്സ് രീതിയിലേക്ക് മാറാം.'), ('A', 'A', 'ഇത് കസ്റ്റമർക്ക് അയക്കാൻ എളുപ്പമാണോ?'), ('V', 'wide', 'വാട്സാപ്പ് വഴി ഒറ്റ ക്ലിക്കിൽ ബിൽ അയക്കാം.'), ('V', 'V', 'പണം നൽകിയ വിവരങ്ങളും പെട്ടെന്ന് അറിയാൻ സാധിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ നടപ്പിലാക്കും.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='പുതിയ കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. കടയിലെ ബില്ലിംഗ് ഡിജിറ്റൽ ആക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Send this video to your friend who is starting a new shop. This will help make billing digital.',
 cap_mg='Puthiya kada thudangunna ningalude suhruthinu ee video ayachu kodukku. Kaddayile billing digital aakkan ithu sahayikkum.')
