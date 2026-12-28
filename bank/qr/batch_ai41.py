# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd196', 'restaurant', 'A', 'office', 'കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇതെത്തിക്കൂ!', [('A', 'wide', 'രാഹുലേ, പുതിയ റെസ്റ്റോറന്റിൽ ക്യൂആർ മെനു സെറ്റ് ചെയ്യണമെന്നുണ്ടോ?'), ('V', 'V', 'നേഹേ, ഉണ്ട്, മേശപ്പുറത്ത് ക്യൂആർ വെക്കുന്നത് പ്രിന്റിംഗ് ഒഴിവാക്കും.'), ('A', 'A', 'തുടങ്ങുമ്പോൾ തന്നെ ഇത് സെറ്റ് ചെയ്യണോ?'), ('V', 'wide', 'ആദ്യം തന്നെ ചെയ്താൽ പേപ്പർ മെനുവിന്റെ അനാവശ്യ ചെലവ് ലാഭിക്കാം.'), ('V', 'V', 'മാത്രമല്ല വിഭവങ്ങൾ മാറുമ്പോഴും എളുപ്പത്തിൽ അപ്ഡേറ്റ് ആകുകയും ചെയ്യും.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇതും പറഞ്ഞ് കൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['qr'][0], theme='crm',
 cap_ml='പുതിയ റെസ്റ്റോറന്റ് തുടങ്ങുന്ന സമയത്ത് തന്നെ ക്യൂആർ മെനു ഒരുക്കുന്നത് അനാവശ്യ ചെലവ് ഒഴിവാക്കും. പെട്ടെന്ന് വിവരങ്ങൾ മാറ്റാനും ഇത് സഹായിക്കും. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Setting up a QR menu right at launch saves print overhead for new restaurants. Updates become instant and clean. Send this to a friend starting a shop.',
 cap_mg='Pudiya restaurant thudanguumpol QR menu set cheythaal print overhead kuraykkam. Pudiya kada thudangunna koottukaaranu ayachu kodukkoo.')
