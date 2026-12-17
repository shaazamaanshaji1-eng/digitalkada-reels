# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd102', 'email_problem', 'B', 'cafe', 'ബിസിനസ് ഇമെയിൽ ഐഡി വളരെ പ്രധാനമോ?', [('A', 'wide', 'റോഷാ, ബിസിനസ് ഇമെയിൽ ഐഡി വളരെ പ്രധാനമോ?'), ('V', 'V', 'ആൽവിനേ, സാധാരണ മെയിലിന് പകരം സ്വന്തം ഡൊമെയ്ൻ ഉപയോഗിക്കാം.'), ('A', 'A', 'ഇതുകൊണ്ട് എന്ത് നേട്ടമാണുള്ളത്?'), ('V', 'wide', 'ഉപഭോക്താക്കൾക്ക് കൂടുതൽ വിശ്വാസ്യത തോന്നാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'ബ്രാൻഡിന്റെ മൂല്യം കൂട്ടാൻ ഇത് നല്ലതാണ്.'), ('A', 'wide', 'ഞാനും ഉടൻ മാറ്റാം.')],
 'വിശ്വാസ്യത കൂട്ടാൻ\nബിസിനസ് ഇമെയിൽ വേണം.', topics.CTAS['care'][0], theme='crm',
 cap_ml='ബിസിനസ് ഇമെയിൽ ഐഡി ഉപയോഗിക്കുന്നത് എന്തുതരം മാറ്റങ്ങൾ ഉണ്ടാക്കുമെന്ന് അറിയാം. ഇത് അറിയേണ്ട കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why a business email matters for your brand trust. Send this to someone who runs a shop.',
 cap_mg='Business email enthuുകൊണ്ട് theerumanikkkanam. ee reel shop thudangunna friendinu send cheyyoo.')
