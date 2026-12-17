# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act103', 'shop_owner', 'A', 'canteen', '3 കാര്യം: എഐ കണ്ടന്റ് പോസ്റ്റിങ്', [('A', 'wide', 'അമലേ, എഐ കണ്ടന്റ് സിസ്റ്റം ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആതിരേ, ഒന്നാമതായി, എഐക്ക് നൽകുന്ന നിർദ്ദേശങ്ങൾ കൃത്യമായിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പോസ്റ്റുകളും ഗ്രാഫിക്സും ഓട്ടോമേറ്റ് ചെയ്താലും ഒരു റിവ്യൂ വേണം.'), ('V', 'V', 'മൂന്നാമതായി, ഒരേ തരത്തിലുള്ള കണ്ടന്റുകൾ തനിയെ വരുന്നത് ഒഴിവാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഈ 3 കാര്യങ്ങൾ നോക്കി സിസ്റ്റം റെഡിയാക്കാം.')],
 'എഐ കണ്ടന്റ് സിസ്റ്റം ചെയ്യുമ്പോൾ\nഈ 3 കാര്യങ്ങൾ ഓർക്കുക.', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ബിസിനസിൽ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സോഷ്യൽ മീഡിയ പേജുകൾ എളുപ്പത്തിൽ കൈകാര്യം ചെയ്യാൻ ഇത് സഹായിക്കും. ഈ ടിപ്പുകൾ ഉപകാരപ്പെട്ടോ?',
 cap_en='3 key things to consider when using AI content automation for your business. This helps manage your social media pages effortlessly. Were these tips helpful?',
 cap_mg='AI content automation business-il cheyyumbol sradhikkenda 3 pradhana karyangal. Ningalude social media pages eluppathil manage cheyyan ithu sahayikkum. Ee tips upakarappatto?')

