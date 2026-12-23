# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd189', 'agency', 'B', 'hotellobby', 'AI എഴുതിയ വിവരങ്ങൾ എല്ലാം ശരിയാണോ?', [('A', 'wide', 'ജെയ്സൺ, AI എഴുതി തരുന്ന വിവരങ്ങൾ പൂർണ്ണമായി വിശ്വസിക്കാമോ?'), ('V', 'V', 'നീതൂ, അല്ല, അതിൽ തെറ്റുകൾ വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഇത് ബിസിനസിൽ ഉപയോഗിക്കേണ്ടത്?'), ('V', 'wide', 'വിവരങ്ങൾ നമ്മൾ തന്നെ ഒരിക്കൽ കൂടി പരിശോധിക്കണം.'), ('V', 'V', 'റൂൾസ് കൃത്യമാക്കിയാൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി വെരിഫൈ ചെയ്തിട്ടേ ഉപയോഗിക്കൂ.')],
 'വിവരങ്ങൾ പരിശോധിക്കുക\nകൃത്യത ഉറപ്പാക്കുക', topics.CTAS['aic'][0], theme='faq',
 cap_ml='AI എഴുതി തരുന്ന വിവരങ്ങൾ കണ്ണടച്ച് വിശ്വസിക്കാമോ? ബിസിനസിൽ ഇത് ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യം.',
 cap_en='Can you blindly trust information written by AI? Important point to keep in mind for your business.',
 cap_mg='AI ezhuthi tharunna vivarangal kannadachu viswasikkamo? Business-il use cheyyumbol sradhikkenda karyam.')
