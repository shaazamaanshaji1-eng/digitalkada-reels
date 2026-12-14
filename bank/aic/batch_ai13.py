# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd056', 'creator_business', 'B', 'cafe', 'AI-കു റൂൾസ് കൊടുക്കാതെവിട്ടാൽ എന്ത്?', [('A', 'wide', 'റോഷാ, എഐ ടൂളുകൾക്ക് വ്യക്തമായ നിർദ്ദേശം നൽകിയില്ലെങ്കിൽ?'), ('V', 'V', 'ആൽവിനേ, അതുകൊണ്ട് എന്തൊക്കെ പ്രശ്നങ്ങൾ വരാം?'), ('A', 'A', 'ഒരേ കാര്യം തന്നെ വീണ്ടും ആവർത്തിക്കാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'തെറ്റായ വിവരങ്ങൾ വരാതിരിക്കാൻ ഇത് നോക്കണം.')],
 'കൃത്യമായ നിയമങ്ങൾ\nഇല്ലാതെ പോകരുത്', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ ടൂളുകൾക്ക് വ്യക്തമായ നിർദ്ദേശങ്ങൾ നൽകാതിരുന്നാൽ എന്തൊക്കെ സംഭവിക്കാം എന്ന് നോക്കാം. ബിസിനസിൽ ഇത് എങ്ങനെ ബാധിക്കുന്നു എന്ന് അറിയാം. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en="Let's see what happens if clear instructions are not given to AI tools. Learn how this affects your business. Share your thoughts.",
 cap_mg='AI toolsukalkku vyakthiyaya nirdeshangal nalkathirunnal enthenke sambhavikkam enn nokkam. Businessil ithu engane badhikkunnu enn ariyam. Ningalude abhiprayangal pankuvekku.')
