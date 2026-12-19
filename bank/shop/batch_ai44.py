# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt196', 'handmade_seller', 'B', 'home', '3 കാര്യം: ഡെലിവറി പ്ലാൻ തയ്യാറാക്കാൻ', [('A', 'wide', 'അരുണേ, ഡെലിവറി പ്ലാൻ എങ്ങനെ തയ്യാറാക്കാം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം കൊറിയർ പങ്കാളികളെ കണ്ടെത്തുക.'), ('A', 'A', 'പിന്നെ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'റിട്ടേൺ പോളിസി കൃത്യമായി എഴുതുക.'), ('V', 'V', 'ഓർഡർ അറിയിപ്പുകൾ കസ്റ്റമർക്ക് അയക്കണം.'), ('A', 'wide', 'ഇത് മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം അല്ലേ?')],
 'ഡെലിവറി പ്ലാൻ\nബിസിനസിന് അത് അത്യാവശ്യം', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറി പ്ലാൻ എങ്ങനെ തയ്യാറാക്കാം എന്ന് നോക്കാം. കൊറിയർ സർവീസും റിട്ടേൺ പോളിസിയും പ്രധാനമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How to set up a delivery plan for your online shop. Courier partners and return policies are key. What are your thoughts?',
 cap_mg='Delivery plan engane thayaaraakkam? Courierum return policyum mukhyamanu. Ningalude abhipraayam enthu?')
