# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd031', 'cafe', 'B', 'cafe', 'കടയിൽ തിരക്കാണോ ക്യൂആർ മെനു സഹായിക്കും', [('A', 'wide', 'റോഷാ, ആളുകൾ വന്നാൽ മെനു കൊടുക്കാൻ വൈകാറുണ്ട്.'), ('V', 'V', 'ആൽവിനേ, അതിന് എന്താണ് ഒരു പോംവഴി.'), ('A', 'A', 'മേശയിൽ തന്നെ കോഡ് വെക്കാം.'), ('V', 'wide', 'വായിച്ചു നോക്കി ഓർഡർ പറയാം.')],
 'തിരക്കേറിയ സമയത്തും,\nഎളുപ്പത്തിൽ ഓർഡർ എടുക്കാം.', topics.CTAS['qr'][0], theme='crm',
 cap_ml='കടയിൽ തിരക്കുള്ളപ്പോൾ ക്യൂആർ മെനു എങ്ങനെ സഹായിക്കും. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How QR menu helps during rush hours. Send this to your friend starting a shop.',
 cap_mg='Kadayil thirakkullappol QR menu engane sahayıkkum. Ithu ningalude koottukaranayappol ayachukodukku.')

