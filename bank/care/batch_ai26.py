# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd113', 'old_website', 'B', 'shop', 'വെബ്സൈറ്റ് ബാക്ക്അപ്പ് കയ്യിലുണ്ടോ?\nഇതൊന്ന് പരിശോധിക്കൂ', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റ് ഉണ്ടല്ലോ, ഇനി എന്തിനാണ് ഈ ബാക്ക്അപ്പ് ഒക്കെ എടുക്കുന്നത്?'), ('V', 'V', 'ബിനൂ, സൈറ്റ് ഹാക്ക് ചെയ്യപ്പെടുകയോ സെർവർ കംപ്ലൈന്റ് ആകുകയോ ചെയ്താൽ എല്ലാം നഷ്ടപ്പെടാം.'), ('A', 'A', 'അയ്യോ, അപ്പോൾ ചെയ്ത വർക്ക് ഒക്കെ വെറുതെയാകുമോ?'), ('V', 'wide', 'അതെ, ബാക്ക്അപ്പ് ഉണ്ടെങ്കിൽ പെട്ടെന്ന് തന്നെ സൈറ്റ് പഴയ പടിയാക്കാൻ സാധിക്കും.'), ('V', 'V', 'മാസത്തിൽ ഒരിക്കലെങ്കിലും ലേറ്റസ്റ്റ് ഫയലുകൾ ബാക്ക്അപ്പ് എടുത്ത് മാറ്റിവെക്കണം.'), ('A', 'wide', 'ഇന്ന് തന്നെ എന്റെ ഡെവലപ്പറോട് ബാക്ക്അപ്പ് ഫയൽ ചോദിക്കണം.')],
 'ബാക്ക്അപ്പ്\nസുരക്ഷയാണ്', topics.CTAS['care'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് ഡാറ്റ സുരക്ഷിതമാണോ? ബാക്ക്അപ്പ് ഫയലുകൾ കൈവശം വെക്കേണ്ടതിന്റെ പ്രാധാന്യം മനസ്സിലാക്കൂ. വെബ്സൈറ്റ് ഉള്ളവർ തീർച്ചയായും ശ്രദ്ധിക്കേണ്ട കാര്യം.',
 cap_en="Is your website backup ready? Learn why keeping a backup is crucial for your business security. Don't risk losing your hard-earned data.",
 cap_mg='Website backup undo? Site data nashtappadathe nokkan ithu mukhyaamanu. Ningal backup edukkarundo?')
