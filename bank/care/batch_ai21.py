# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd093', 'new_business', 'B', 'office', 'ബിസിനസ് ഇമെയിൽ ഐഡി ആവശ്യമില്ലേ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ആവശ്യങ്ങൾക്ക് സാധാരണ ജിമെയിൽ മതിയോ?'), ('V', 'V', 'നേഹേ, ബിസിനസ് ഇമെയിൽ നിങ്ങളുടെ ഡൊമെയ്ൻ പേരിൽ വേണം.'), ('A', 'A', 'അത് എന്തിനാണ് പ്രധാനം?'), ('V', 'wide', 'ഉപഭോക്താക്കൾക്ക് കൂടുതൽ വിശ്വാസ്യത നൽകാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'സ്വന്തം പേരിൽ ഇമെയിൽ വിലാസം ഉണ്ടാക്കുന്നത് എളുപ്പമാണ്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇത് മാറ്റാം.')],
 'ബിസിനസ് ഇമെയിൽ\nവിശ്വാസ്യത കൂട്ടും', topics.CTAS['care'][0], theme='faq',
 cap_ml='ബിസിനസ് ആവശ്യങ്ങൾക്ക് സ്വന്തം ഡൊമെയ്ൻ ഇമെയിൽ ഉപയോഗിക്കുന്നത് എന്തിനാണ് എന്ന് അറിയാമോ? കൂടുതൽ വിശ്വാസ്യത നൽകാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ് ഇമെയിൽ ഐഡി ഇപ്പോൾ തന്നെ പരിശോധിക്കൂ.',
 cap_en='Why use a business email instead of a personal one? It builds trust with your customers. Check your business email setup today.',
 cap_mg='Business-നു സ്വന്തം domain email vendathu enthukondaanu? Customers-nu credibility koottan ithu sahayamakum. Ningalude business email ippol thanne check cheyyoo.')
