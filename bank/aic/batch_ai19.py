# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd086', 'shop_owner', 'A', 'shop', 'എഐ ടൂളുകൾ ബിസിനസിൽ എങ്ങനെ കൂട്ടാം?', [('A', 'wide', 'സുരേഷേ, എഐ ടൂളുകൾ ബിസിനസിൽ എങ്ങനെ ഉപയോഗിക്കാം?'), ('V', 'V', 'ബിനൂ, കുറിപ്പുകളും ആശയങ്ങളും എഐ വഴി തയ്യാറാക്കാം.'), ('A', 'A', 'ഇത് ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'wide', 'എഐ ടൂളുകൾ ഉപയോഗിച്ച് പോസ്റ്റുകൾ ഡ്രാഫ്റ്റ് ചെയ്യാം.'), ('V', 'V', 'ഒരു സിസ്റ്റം വഴി ഇവ ഷെഡ്യൂൾ ചെയ്ത് പോസ്റ്റ് ചെയ്യാം.'), ('A', 'wide', 'ഇതിൽ എന്താണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?')],
 'നിയമങ്ങൾ നൽകി എഐ ഉപയോഗിക്കുക.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ ടൂളുകൾ ബിസിനസിൽ എങ്ങനെ ഉപയോഗിക്കാം എന്ന് നോക്കാം. കൃത്യമായ സിസ്റ്റം വഴി ഇത് ചെയ്യാം. നിങ്ങളുടെ കടയ്ക്കായി ഇത് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='How to use AI tools in business. Learn the right system. Do you use this for your shop?',
 cap_mg='AI tools businessil engane upayogikkam ennu nokkam. Krishthiyamaaya system vazhi ithu cheyyam.')
