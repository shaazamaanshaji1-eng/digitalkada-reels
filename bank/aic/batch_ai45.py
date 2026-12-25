# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act209', 'shop_owner', 'A', 'shop', '3 കാര്യം: എഐ കണ്ടന്റ് ചെയ്യുമ്പോൾ', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് കണ്ടന്റിന് എഐ ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ബിനൂ, ഒന്ന്, എഐ ഉണ്ടാക്കുന്ന വിവരങ്ങൾ കൃത്യമാണോ എന്ന് മനുഷ്യൻ പരിശോധിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, എന്ത് പറയാം എന്ത് പറയാൻ പാടില്ല എന്ന് കൃത്യമായ റൂൾസ് സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'മൂന്ന്, കണ്ടന്റുകൾ മുൻകൂട്ടി തയ്യാറാക്കി ഷെഡ്യൂൾ ചെയ്യാനുള്ള സിസ്റ്റം ഉണ്ടാക്കണം.'), ('A', 'wide', 'ഈ 3 കാര്യങ്ങളും ഞാൻ ശ്രദ്ധിക്കാം.')],
 'എഐ കണ്ടന്റ് ശരിയായി ഉപയോഗിക്കൂ.\nസമയവും അധ്വാനവും ലാഭിക്കൂ.', topics.CTAS['aic'][0], theme='tip',
 cap_ml='എഐ വഴി കണ്ടന്റ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. കൃത്യമായ റൂൾസ് നൽകാനും റിവ്യൂ ചെയ്യാനും മറക്കരുത്. നിങ്ങളുടെ സോഷ്യൽ മീഡിയ എളുപ്പമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='3 essential tips for using AI in business content: Review accuracy, set strict rules, and build a scheduling system. Are you following these?',
 cap_mg='AI content use cheyyumbol ee 3 kaaryangal meenamaayum nokkanam. Clear rules setup cheythaal kooduthal eluppamaakum. Ningal ithu sradhikkaarundo?')

