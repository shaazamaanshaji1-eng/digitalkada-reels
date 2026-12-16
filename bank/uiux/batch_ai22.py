# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd103', 'website_owner', 'A', 'teashop', 'നല്ല ഡിസൈൻ എന്നാൽ നിറങ്ങൾ മാത്രമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റിൽ നല്ല കളർ കൊടുത്താൽ ഡിസൈൻ മികച്ചതാകുമോ?'), ('V', 'V', 'അനൂ, ഒരിക്കലുമില്ല, കാണാൻ ഭംഗിയുള്ള നിറം മാത്രം പോരാ.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെ കാര്യങ്ങളാണ് അതിൽ പ്രധാനം?'), ('V', 'wide', 'ചെറിയ ഫോണുകളിൽ പോലും വ്യക്തമായി വായിക്കാൻ പറ്റണം.'), ('V', 'V', 'വായനക്കാർക്ക് ആവശ്യമായ വിവരങ്ങൾ പെട്ടെന്ന് കണ്ടെത്താൻ കഴിയണം.'), ('A', 'wide', 'ഭംഗിയേക്കാൾ പ്രധാനം ലളിതമായ ഉപയോഗമാണെന്ന് മനസ്സിലായി.')],
 'നിറങ്ങളിൽ മാത്രമല്ല ഡിസൈൻ\nഎളുപ്പത്തിൽ ഉപയോഗിക്കാനും കഴിയണം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റിൽ നിറങ്ങൾ മാത്രം നന്നായാൽ പോരാ. ഉപയോക്താക്കൾക്ക് ഫോണിൽ വായിക്കാൻ എളുപ്പമുള്ള ഡിസൈൻ നൽകുകയാണ് പ്രധാനം. നിങ്ങളുടെ അഭിപ്രായം താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Good UI UX design is not just about choosing bright colours for a website. Readable text on small phones and simple layout matter most. Is your site readable on mobile?',
 cap_mg='Website-il nalla color koduthal maathram aayilla. Phone-il clear aayi vaayikkaan pattunnathaanu nalla design. Ningalute opinion comment cheyyoo.')
