# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd089', 'home_baker', 'B', 'home', 'സ്വന്തം വെബ്സൈറ്റോ ആമസോണോ?\nഈ വീடியോ നോക്കൂ', [('A', 'wide', 'അരുണേ, ഞാൻ കേക്കുകൾ ഓൺലൈൻ വിൽക്കണം. എവിടെ തുടങ്ങണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ചോദിക്കൂ: എന്റെ കാസ്റ്റമർ ആരാണ്?'), ('A', 'A', 'എന്റെ ആഴ്ചയിലെ അയൽക്കാർ തന്നെയാണ്.'), ('V', 'wide', 'അപ്പോൾ സ്വന്തം വെബ്സൈറ്റ് നല്ലത്. മാർക്കറ്റ്പ്ലേസിൽ കമ്മീഷൻ വരും.'), ('A', 'A', 'സ്വന്തം സൈറ്റിൽ എന്റെ ബ്രാൻഡ് കഴിഞ്ഞവരെ ഓർമ്മിക്കും.'), ('V', 'V', 'ശരി, സ്വന്തം സൈറ്റിൽ ഡാറ്റ സ്വന്തം ആണ്. വെബ്സൈറ്റ് തുടങ്ങാൻ മറ്റൊരു സ്ഥലത്തും പരിശോധിക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഡമായൽ ചെയ്യും.')],
 'സ്വന്തം ബ്രാൻഡ് സ്വന്തം സൈറ്റിൽ\nഈ വീഡിയോ അയയ്ക്കൂ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഹോം ബേക്കർമാർക്ക് ഓൺലൈൻ ഷോപ്പ് ആരംഭിക്കുമ്പോൾ സ്വന്തം വെബ്സൈറ്റിലേക്കോ മാർക്കറ്റ്പ്ലേസിലേക്കോ മാറ്റേണ്ടത് ആരാണ്? സ്വന്തം കാസ്റ്റമർ ബേസ് ഉണ്ടെങ്കിൽ സ്വന്തം സൈറ്റ് നല്ലതാണ്. അങ്ങനെയാണോ നിങ്ങളുടെ ബിസിനസ്?',
 cap_en='Home bakers starting an online shop: Own website or marketplace? If you have a loyal local customer base, an own site is often better for brand retention. Is your business like that?',
 cap_mg='Home bakers online shop start cheyyum aanu? Own website aano marketplace aano? Local customers undallo own site brand retain cheyyum. Nee business-aane?')

