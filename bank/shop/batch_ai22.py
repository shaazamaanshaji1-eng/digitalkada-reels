# shop: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd102', 'spices_export', 'B', 'office', 'ഡെലിവറി പ്ലാൻ എങ്ങനെ തയ്യാറാക്കാം?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറി പ്ലാൻ എങ്ങനെ തയ്യാറാക്കാം?'), ('V', 'V', 'നേഹേ, ഷിപ്പിംഗ് രീതികളും റിട്ടേൺ പോളിസിയും ആദ്യം തീരുമാനിക്കണം.'), ('A', 'A', 'ഓർഡർ ലഭിച്ചാൽ എങ്ങനെ അറിയും?'), ('V', 'wide', 'സിസ്റ്റത്തിൽ ഓർഡർ നോട്ടിഫിക്കേഷൻ ലഭിക്കുന്ന രീതി വേണം.'), ('V', 'V', 'സാധനങ്ങളുടെ സ്റ്റോക്ക് ദിവസവും കൃത്യമായി മാനേജ് ചെയ്യണം.'), ('A', 'wide', 'ഡെലിവറി പ്രോസസ് വ്യക്തമായി പ്ലാൻ ചെയ്യാം.')],
 'കൃത്യമായ ഡെലിവറി\nസന്തോഷമുള്ള കസ്റ്റമർ', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വിൽപന തുടങ്ങും മുൻപ് ഷിപ്പിംഗ് രീതികളും റിട്ടേൺ പോളിസിയും പ്ലാൻ ചെയ്യണം. ദിവസേനയുള്ള സ്റ്റോക്ക് മാനേജ്\u200cമെന്റും ഓർഡർ നോട്ടിഫിക്കേഷനും പ്രധാനം. ഡെലിവറി സിസ്റ്റം എങ്ങനെ ക്രമീകരിക്കും?',
 cap_en='Before selling online, set up a shipping plan and return policy. Daily stock management and order notifications are critical. How are you managing deliveries?',
 cap_mg='Online selling thudangum munpu shipping plan, return policy thirumanikkanam. Daily stock management mukhyamaanu. Ningalude delivery system enganeyaanu?')
