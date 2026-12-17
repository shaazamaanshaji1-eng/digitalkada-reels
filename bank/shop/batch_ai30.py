# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd135', 'home_baker', 'A', 'home', 'Own website aano Amazon aano?', [('A', 'wide', 'അരുണേ, സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ്പ്ലേസ് മതിയോ?'), ('V', 'V', 'സ്നേഹേ, സ്വന്തം സൈറ്റ് ആണെങ്കിൽ കസ്റ്റമർ നിങ്ങളുടെ മാത്രം സ്വന്തമാകും.'), ('A', 'A', 'മറ്റേതിൽ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'അവിടെ അവരുടെ ട്രാഫിക്കും നിയമങ്ങളും ആണ്.'), ('V', 'V', 'കമ്മീഷനും നൽകേണ്ടി വരും.'), ('A', 'wide', 'സ്വന്തം സൈറ്റ് തന്നെ നല്ലത്.')],
 'സ്വന്തം ബ്രാൻഡ്\nവളർത്താം എളുപ്പത്തിൽ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ്പ്ലേസ് വേണോ? സ്വന്തം സൈറ്റിന്റെ ഗുണങ്ങൾ എന്തൊക്കെ എന്ന് അറിയാം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Should you choose your own website or a marketplace? Know the benefits of your own site. Send this to friends.',
 cap_mg='Swantham website venoo atho marketplace venoo? Swantham site-inte gunangal arinjaam. Ithu kootukaarkku ayachu kodukkoo.')

duo('spd137', 'handmade_seller', 'B', 'home', 'Home bakers-nu online shop venamo?', [('A', 'wide', 'അരുണേ, ഹോം ബേക്കർമാർക്ക് ഓൺലൈൻ ഷോപ്പ് വേണോ?'), ('V', 'V', 'സ്നേഹേ, ഉൽപ്പന്നങ്ങൾ കാണിക്കാനും ഓർഡർ എടുക്കാനും ഇത് നല്ലതാണ്.'), ('A', 'A', 'സ്റ്റോക്ക് എങ്ങനെ നോക്കും?'), ('V', 'wide', 'പ്രതിദിനം ഓർഡറും സ്റ്റോക്കും ആര് നോക്കുമെന്ന് തീരുമാനിക്കണം.'), ('V', 'V', 'ഉൽപ്പന്നങ്ങളുടെ ഫോട്ടോയും വിലയും വ്യക്തമായി നൽകണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തുടങ്ങാം.')],
 'ഓൺലൈൻ ഷോപ്പ്\nതുടങ്ങാം ഇന്ന് തന്നെ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഹോം ബേക്കർമാർക്ക് ഓൺലൈൻ ഷോപ്പ് എന്തിന് വേണം എന്ന് നോക്കാം. ഓർഡറുകൾ എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why home bakers need an online shop. This helps make orders easy. Send this to friends.',
 cap_mg='Home bakers-nu online shop enthinu venam ennu nokkaam. Ithu kootukaarkku ayachu kodukkoo.')
