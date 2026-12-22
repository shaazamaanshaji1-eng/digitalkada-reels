# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd152', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്നോ? \nഡൊമെയ്ൻ ഇപ്പോൾ തന്നെ!', [('A', 'wide', 'ആസിഫേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ഇനിയും സമയമുണ്ട്, ഇപ്പോൾ തന്നെ ഡൊമെയ്ൻ എടുക്കണോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും, നല്ലൊരു പേര് കിട്ടാൻ വൈകരുത്. മറ്റാരെങ്കിലും അത് എടുത്തു പോയാലോ?'), ('A', 'A', 'വെബ്സൈറ്റ് പിന്നീട് ഉണ്ടാക്കിയാൽ പോരേ?'), ('V', 'wide', 'മതി, പക്ഷേ നിങ്ങളുടെ ബ്രാൻഡ് പേര് ലോക്ക് ചെയ്തു വെക്കുന്നത് എപ്പോഴും നല്ലതാണ്.'), ('V', 'V', 'പിന്നീട് ബിസിനസ് ഇമെയിൽ തുടങ്ങാനും ഇത് ഉപകരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ഐഡിയ ഉള്ളവർക്ക് ഇത് അയച്ചു കൊടുക്കാം, അവർക്കും ഉപകാരപ്പെടും.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന \nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['care'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾ ശ്രദ്ധിക്കാൻ. നിങ്ങളുടെ ബ്രാൻഡ് പേര് നഷ്ടപ്പെടാതിരിക്കാൻ മുൻകൂട്ടി ഡൊമെയ്ൻ ബുക്ക് ചെയ്യാം. ഈ വിവരം പ്രവാസിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to start a business in Kerala? Book your domain name early to secure your brand identity. Share this with a friend in the Gulf.',
 cap_mg='Nattil business thudangan plan undo? Domain ippo thanne edukkoo. Share this with your friends in Gulf.')
