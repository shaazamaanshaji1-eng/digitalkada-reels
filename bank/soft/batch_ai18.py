# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd077', 'service_business', 'B', 'hotellobby', 'കസ്റ്റം സോഫ്റ്റ്വെയർ ചെയ്യാൻ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'ജെയ്സൺ, നമ്മുടെ സർവീസ് ബിസിനസ്സിന് ഒരു കസ്റ്റം വെബ് ആപ്പ് വേണമെന്ന് കരുതി.'), ('V', 'V', 'നീതൂ, നല്ലതാണ്, പക്ഷേ വെറുതെ പണിയുന്നതിന് മുൻപ് ചില കാര്യങ്ങൾ തീരുമാനിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'നിങ്ങളുടെ ടീമിൽ എത്ര പേർ ഇത് ഉപയോഗിക്കും എന്ന് ആദ്യം നോക്കണം.'), ('V', 'V', 'അതുപോലെ ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഇതെല്ലാം നേരത്തെ അറിഞ്ഞാൽ പ്ലാനിംഗ് എളുപ്പമാകും.')],
 'കൃത്യമായി പ്ലാൻ ചെയ്യൂ\nമികച്ച സോഫ്റ്റ്വെയർ പണിയൂ', topics.CTAS['soft'][0], theme='new',
 cap_ml='കസ്റ്റം സോഫ്റ്റ്വെയർ നിർമ്മിക്കുന്നതിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സർവീസ് ബിസിനസ്സ് മെച്ചപ്പെടുത്താൻ ഈ ടിപ്സ് സഹായിക്കും. കേരളത്തിലെ ബിസിനസ് ഉടമകൾക്ക് വേണ്ടി.',
 cap_en='Important things to check before building custom software for your service business. Plan well to avoid future issues. Have you planned your software requirements?',
 cap_mg='Custom software cheyyum munpu enthu nokkanam? Business owners-nu upakarappadunna kurachu tips. Ningal software-ine kurichu aalochikkunnundo?')

