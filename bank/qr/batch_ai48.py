# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd231', 'boutique', 'B', 'shop', 'എന്താണ് ക്യൂആർ മെനുവിന്റെ ചിലവ്?', [('A', 'wide', 'സുരേഷേ, എന്താണ് ക്യൂആർ മെനുവിന്റെ ചിലവ് തീരുമാനിക്കുന്നത്?'), ('V', 'V', 'ബിനൂ, ഡിസൈൻ, പേജുകളുടെ എണ്ണം എന്നിവയാണ് പ്രധാന ഘടകങ്ങൾ.'), ('A', 'A', 'ഡെവലപ്പർ മാറ്റങ്ങൾ വരുത്തി തരുമോ?'), ('V', 'wide', 'അത് പ്രൊജക്റ്റിന്റെ സ്വഭാവം അനുസരിച്ചിരിക്കും.'), ('V', 'V', 'ആവശ്യമായ ഫീച്ചറുകൾ എന്തൊക്കെയാണെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ചിലവ് തീരുമാനിക്കുന്ന ഘടകങ്ങൾ,\nതുടക്കത്തിൽ തന്നെ ചോദിച്ചറിയൂ.', topics.CTAS['qr'][0], theme='new',
 cap_ml='ഡിജിറ്റൽ മെനുവിന്റെ ചിലവ് എന്തൊക്കെ കാര്യങ്ങൾ അനുസരിച്ചാണ് മാറുന്നത് എന്ന് നോക്കാം. ഇത് പുതിയ ഷോപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='See what factors determine the cost of a digital menu. Send this to a friend starting a new shop.',
 cap_mg='Digital menu-inte chilavu enthokke karyangal anusarichu marunnu ennu nokkam. Ith puthiya shop thudanguna kootukaranu ayachu kodukku.')

