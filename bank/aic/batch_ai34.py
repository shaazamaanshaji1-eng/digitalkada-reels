# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd153', 'shop_owner', 'A', 'shop', 'AI എഴുതിയ കണ്ടന്റിൽ ഈ പിഴവ് വരുമോ?', [('A', 'wide', 'സുരേഷേ, എഐ എഴുതുന്ന കണ്ടന്റ് നേരിട്ട് പോസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'ബിനൂ, റൂൾസ് കൊടുത്തില്ലെങ്കിൽ എഐ ഒരേ കാര്യം വീണ്ടും പറയും.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'ആളുകൾക്ക് മടുപ്പ് തോന്നും, തെറ്റായ വിവരങ്ങളും വരാം.'), ('V', 'V', 'കൃത്യമായ നിർദ്ദേശങ്ങൾ നൽകി നിലവാരം പരിശോധിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ ഇത് ശ്രദ്ധിക്കാം.')],
 'റൂൾസ് ഇല്ലാത്ത എഐ\nപേജിന്റെ റീച്ച് കളയും.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ എഴുതുന്ന കണ്ടന്റിൽ ഈ പിഴവ് ശ്രദ്ധിക്കണം. കൃത്യമായ റൂൾസ് നൽകിയില്ലെങ്കിൽ പേജിനെ ബാധിക്കും. നിങ്ങളുടെ ബിസിനസ് പേജിൽ എഐ ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Check this mistake in AI-written content. Without proper rules, it affects your page. Do you use AI for your business page?',
 cap_mg='AI ezhuthunna content-il ithu sradhikkanam. Rules illenkil page-ine baadhikkum. Ningal AI upayogikkunundo?')

