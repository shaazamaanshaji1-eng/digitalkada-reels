# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwt137', 'institute', 'B', 'classroom', '3 കാര്യം: പുതിയ സംരംഭകർ', [('A', 'wide', 'ആദർശേ, പുതിയ സംരംഭകർ വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ഡൊമൈൻ നെയിം നിങ്ങളുടെ സ്വന്തം പേരിൽ വാങ്ങുക.'), ('A', 'A', 'ഡെവലപ്പർ അല്ലേ സാധാരണയായി അത് വാങ്ങി തരുന്നത്?'), ('V', 'wide', 'അത് നിങ്ങളുടെ അക്കൗണ്ടിൽ തന്നെ രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'V', 'അക്കൗണ്ട് ആക്സസ് പിന്നീട് നഷ്ടപ്പെടാതിരിക്കാൻ ഇത് വേണം.'), ('A', 'wide', 'ഈ വിവരം അറിഞ്ഞത് വളരെ നന്നായി.')],
 'ഡൊമൈൻ നിയന്ത്രണം\nഎപ്പോഴും നിങ്ങളുടെ കയ്യിൽ', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഡൊമൈൻ രജിസ്ട്രേഷനിൽ വരുത്തുന്ന തെറ്റുകൾ ഒഴിവാക്കൂ. പുതിയ സംരംഭകർ ആയ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are three important things to note when starting a website? Avoid mistakes in domain registration. Send this to friends starting new ventures.',
 cap_mg='Website thudangumbol shraddhikkenda moonu karyangal enthennu ariyaamo? Domain registration-il varutha thettukal ozhivakku.')
