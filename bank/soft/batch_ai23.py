# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd103', 'trader', 'B', 'shop', 'ബിസിനസ്സിന് കസ്റ്റം വെബ് ആപ്പ് വേണോ?', [('A', 'wide', 'സുരേഷേ, വ്യാപാരത്തിന് സ്വന്തമായി വെബ് ആപ്പ് ചെയ്യുന്നത് നല്ലതാണോ?'), ('V', 'V', 'ബിനൂ, സ്റ്റോക്കും ഓർഡറുകളും സ്വന്തം ശൈലിയിൽ ചെയ്യണമെങ്കിൽ നല്ലതാണ്.'), ('A', 'A', 'ആർക്കൊക്കെയാണ് ഇത് കൂടുതൽ ഉപകാരപ്പെടുന്നത്?'), ('V', 'wide', 'സാധാരണ ടൂളുകളിൽ ഒതുങ്ങാത്ത വലിയ ബിസിനസ് രീതികൾ ഉള്ളവർക്ക്.'), ('V', 'V', 'സ്റ്റാഫുകൾക്കും ഡാറ്റ സുരക്ഷയ്ക്കും ഇത് സഹായിക്കും.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ.', topics.CTAS['soft'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് ആവശ്യങ്ങൾക്ക് അനുസരിച്ച് മാറ്റാൻ കഴിയുന്നവയാണ് കസ്റ്റം വെബ് ആപ്പുകൾ. സ്റ്റോക്കും ഓർഡറുകളും മാനേജ് ചെയ്യാൻ ഇത് സഹായിക്കും. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Custom web apps adapt to your specific trading workflow, stock management, and order processing. Share this with a friend starting a new shop.',
 cap_mg='Custom web app ningalude business-inu aavashyamaano? Stock, orders ellam sahayaikkkum. Ee video puthiya kada thudangunna koottukaaranu ayachu kodukkoo.')
