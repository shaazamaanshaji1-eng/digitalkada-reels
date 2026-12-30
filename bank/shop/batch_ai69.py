# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd308', 'nri_seller', 'A', 'gulfoffice', 'ഓൺലൈൻ കട ആരാണ് ദിവസവും നോക്കേണ്ടത്?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് ഓൺലൈൻ കട നടത്തുമ്പോൾ സ്റ്റോക്ക് ആര് നോക്കും?'), ('V', 'V', 'ഷഹാനേ, ദിവസവും ഓർഡറും സ്റ്റോക്കും ആര് നിയന്ത്രിക്കും എന്ന് നേരത്തെ തീരുമാനിക്കണം.'), ('A', 'A', 'അത് വെബ്സൈറ്റ് ഉണ്ടാക്കുന്ന ആളുകൾ ചെയ്യില്ലേ?'), ('V', 'wide', 'ഇല്ല, അത് കട നടത്തുന്ന നിങ്ങളോ നിങ്ങളുടെ ജീവനക്കാരോ ചെയ്യേണ്ട കാര്യമാണ്.'), ('V', 'V', 'ദിവസേനയുള്ള കാര്യങ്ങൾ നോക്കാൻ ഒരാളെ ചുമതലപ്പെടുത്തുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'അത് ശരിയാണല്ലോ, നാട്ടിലെ ടീമിനെ അതിനായി ചുമതലപ്പെടുത്താം.')],
 'ഓപ്പറേഷൻ നോക്കാൻ\nകൃത്യമായ ആൾ വേണം', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ വെബ്സൈറ്റ് ഉണ്ടാക്കിയത് കൊണ്ട് മാത്രം കാര്യമായില്ല, ദിവസവും ഓർഡറുകൾ മാനേജ് ചെയ്യാൻ ആൾ വേണം. വിദേശത്തിരുന്ന് ബിസിനസ് ചെയ്യുമ്പോൾ ഇത് പ്രത്യേകം ശ്രദ്ധിക്കുക. നിങ്ങൾ എങ്ങനെയാണ് ഇത് ചെയ്യാറുള്ളത്?',
 cap_en='Having a website is not enough; daily order processing needs dedicated handling. Make sure your local operations team is ready. How do you manage yours?',
 cap_mg='Online website undakkiyath kondu mathramayilla, daily orders manage cheyyaan aal venam. Ningal enganeyaanu ithu cheyyarullath?')
