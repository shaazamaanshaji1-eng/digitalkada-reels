# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd227', 'website_owner', 'A', 'cafe', 'നല്ല ഡിസൈൻ എന്നാൽ വെറും നിറങ്ങളാണോ?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റിന് നല്ല കളർ കൊടുത്താൽ ഡിസൈൻ മികച്ചതാകുമോ?'), ('V', 'V', 'ആൽവിനേ, അല്ല, നല്ല കളർ യുഐ മാത്രമാണ്. കണ്ടന്റ് വായിക്കാൻ പറ്റുന്നതും എളുപ്പത്തിൽ കാര്യം നടക്കുന്നതുമാണ് ഡിസൈൻ.'), ('A', 'A', 'അപ്പോൾ ഡിസൈൻ തീരുമാനിക്കുന്നത് എന്താണ്?'), ('V', 'wide', 'എല്ലാ സ്ക്രീനിലും വ്യക്തമായി കാണുകയും വഴി തെറ്റാതെ ബട്ടണുകൾ കണ്ടെത്തുകയും വേണം.'), ('V', 'V', 'ഏത് വയസ്സിലുള്ളവർക്കും തനിയെ ഉപയോഗിക്കാൻ പറ്റുന്ന രീതിയിലാണ് നല്ല യുഎക്സ് ഡിസൈൻ ചെയ്യുക.'), ('A', 'wide', 'മനസ്സിലായി, ഡിസൈൻ മാറ്റങ്ങൾ ഇനി കൃത്യമായി ആവശ്യപ്പെടാം.')],
 'നിറം മാത്രമല്ല ഡിസൈൻ\nഎളുപ്പത്തിൽ ഉപയോഗിക്കാനും കഴിയണം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ഡിസൈൻ ചെയ്യുമ്പോൾ നിറങ്ങൾക്ക് പുറമെ എഴുത്തുകൾ വായിക്കാൻ കഴിയുന്നതും ബട്ടണുകൾ വ്യക്തമായതും ആണെന്ന് ഉറപ്പാക്കുക. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ഡിസൈൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Good design is not just about choosing shiny colors for your website. Clear buttons and easy navigation matter most. Comment DESIGN to know more.',
 cap_mg='Website design cheyyumbol nalla colors maathramaano nokkunnath? Samshayangalkku thazhe DESIGN enn comment cheyyu.')
