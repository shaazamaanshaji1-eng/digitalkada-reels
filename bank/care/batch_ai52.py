# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd241', 'domain_lost', 'A', 'teashop', 'ഡൊമെയ്ൻ ഡെവലപ്പർ ഇന്റ പേരിൽ ആണോ?\nഇത് ചെക്ക് ചെയ്യുക', [('A', 'wide', 'വിഷ്ണൂ, നമ്മുടെ വെബ്സൈറ്റ് പേര് എന്റെ പേരിൽ തന്നെയല്ലേ?'), ('V', 'V', 'അനൂ, പലപ്പോഴും ഡെവലപ്പർമാരുടെ ഇമെയിൽ ഐഡിയിലായിരിക്കും ഇത് രജിസ്റ്റർ ചെയ്യുന്നത്.'), ('A', 'A', 'അതിലെന്തെങ്കിലും കുഴപ്പമുണ്ടോ? സൈറ്റ് നടക്കുന്നുണ്ടല്ലോ.'), ('V', 'wide', 'ഭാവിയിൽ ഡെവലപ്പർ മാറിയാൽ ഡൊമെയ്ൻ കൺട്രോൾ കിട്ടാൻ പ്രയാസമാകും.'), ('V', 'V', 'എപ്പോഴും ബിസിനസ് ഉടമയുടെ ഇമെയിൽ ഐഡിയിൽ തന്നെ ഡൊമെയ്ൻ വാങ്ങാൻ ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'അത് ശരിയാണ്, പേരും കൺട്രോളും നമ്മുടെ കയ്യിൽ തന്നെ വേണം.')],
 'സ്വന്തം പേരിൽ\nഡൊമെയ്ൻ വാങ്ങൂ', topics.CTAS['care'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് ഡൊമെയ്ൻ ആരുടെ പേരിലാണ്? ഡെവലപ്പറുടെ പേരിലാണെങ്കിൽ ഭാവിയിൽ നിങ്ങൾക്ക് സൈറ്റിന്റെ പൂർണ്ണ നിയന്ത്രണം ലഭിക്കാതെ വന്നേക്കാം. ഇത് ഉടൻ പരിശോധിക്കൂ.',
 cap_en="Who owns your website domain? If it's in the developer's name, you might lose control in the future. Check this immediately.",
 cap_mg='Ningalude website domain aaroode peril aanu? Developerude peril aanengil bhaviyil ningalkku sitinte poornna niyanthranam labhikkathe vannekkām. Ithu udan parishodhikkū.')
