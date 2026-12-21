# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd220', 'boutique', 'A', 'office', 'സ്വന്തം വെബ്സൈറ്റോ അതോ ആമസോൺ\nപോലുള്ള സൈറ്റുകളോ നല്ലത്?', [('A', 'wide', 'രാഹുലേ, ബുട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റ് തുടങ്ങണോ അതോ ആമസോണിൽ വിൽക്കണോ?'), ('V', 'V', 'നേഹേ, രണ്ടിനും ഗുണങ്ങളുണ്ട്. ആമസോണിൽ അവർക്ക് വലിയ കസ്റ്റമർ ബേസ് ഉണ്ട്.'), ('A', 'A', 'അപ്പോൾ അവിടെ വിൽക്കുന്നതല്ലേ ലാഭം?'), ('V', 'wide', 'പക്ഷേ അവിടെ നിങ്ങളുടെ ബ്രാൻഡിന് പകരം അവരുടെ നിയമങ്ങളാണ് നടക്കുക.'), ('V', 'V', 'സ്വന്തം സൈറ്റാണെങ്കിൽ കസ്റ്റമർ ഡാറ്റ നിങ്ങളുടെ കയ്യിൽ ഉണ്ടാകും.'), ('A', 'wide', 'അപ്പോൾ ഭാവിയിൽ സ്വന്തം സൈറ്റ് തന്നെയാണ് നല്ലത് അല്ലേ?')],
 'ബ്രാൻഡ് വളർത്താൻ\nസ്വന്തം സൈറ്റ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബുട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ് പ്ലേസ് മതിയോ? രണ്ടിന്റെയും വ്യത്യാസം ഈ വീഡിയോയിൽ കാണാം. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ എന്താണ്?',
 cap_en="Choosing between your own website and marketplaces like Amazon. Understand what fits your boutique's growth strategy. What is your business goal?",
 cap_mg='Sowntham website aano Amazon poleyulla market place aano nallath? Boutique business thudangumpol ithu arinjirikkanam. Ningalude abhiprayam enthaanu?')

duo('spd225', 'boutique', 'B', 'shop', 'ഡൊമെയ്ൻ സ്വന്തം പേരിൽ\nതന്നെ എടുക്കണമെന്ന് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, ബുട്ടീക്കിന് വെബ്സൈറ്റ് ഉണ്ടാക്കാൻ കൊടുത്തു, ഡൊമെയ്ൻ അവർ എടുത്തു തരാമെന്ന് പറഞ്ഞു.'), ('V', 'V', 'ബിനൂ, അത് നിങ്ങളുടെ ഇമെയിൽ ഐഡിയിൽ തന്നെയാണെന്ന് ഉറപ്പ് വരുത്തണം.'), ('A', 'A', 'അതിലെന്താണ് ഇത്ര കാര്യം?'), ('V', 'wide', 'അല്ലെങ്കിൽ ഭാവിയിൽ സൈറ്റിന്റെ ഉടമസ്ഥാവകാശത്തിൽ പ്രശ്നങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'അഡ്മിൻ ആക്സസ് എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ തന്നെ സൂക്ഷിക്കുക.'), ('A', 'wide', 'ശരിയാണ്, ഉടമസ്ഥാവകാശം നമ്മുടെ കയ്യിൽ തന്നെ ഇരിക്കണം.')],
 'ഡൊമെയ്ൻ നിയന്ത്രണം\nനിങ്ങളുടെ കയ്യിൽ വേണം', topics.CTAS['shop'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് നിർമ്മിക്കുമ്പോൾ ഡൊമെയ്ൻ നിയന്ത്രണം നിങ്ങളുടെ കയ്യിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കുക. ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Always ensure you have domain and admin access for your business website. Avoid future ownership issues. Share this with your business friends.',
 cap_mg='Domain ownership eppozhum ningalude peril aayirikkanam. Ithu maatti veക്കalle. Business cheyyunna kootukaarkku ayachu kodukkoo.')

