# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld195', 'freelancer', 'B', 'office', 'കസ്റ്റമേഴ്സിന് ഇൻവോയ്സ് അയക്കാൻ', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റുകൾക്ക് പെട്ടെന്ന് ഇൻവോയ്സ് അയക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, ഡിജിറ്റൽ ഇൻവോയ്സ് ഫോർമാറ്റ് തയ്യാറാക്കി സൂക്ഷിക്കുക.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് കസ്റ്റമർക്ക് എത്തിക്കുന്നത്?'), ('V', 'wide', 'മെയിൽ വഴിയോ വാട്സാപ്പ് വഴിയോ ഒറ്റക്ലിക്കിൽ അയക്കാം.'), ('V', 'V', 'കൃത്യമായ സമയത്ത് പേയ്മെന്റ് റിമൈൻഡറും നൽകാം.'), ('A', 'wide', 'ഈ രീതി എന്റെ സമയം ഒരുപാട് ലാഭിക്കും.')],
 'ഇൻവോയ്സ് വേഗത്തിലാക്കൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='കസ്റ്റമേഴ്സിന് പെട്ടെന്ന് ഇൻവോയ്സ് അയക്കാൻ ഡിജിറ്റൽ മാർഗ്ഗങ്ങൾ ഉപയോഗിക്കാം. ഒറ്റക്ലിക്കിൽ മെയിലോ വാട്സാപ്പോ വഴി ഇത് അയക്കാം. ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Use digital methods to send invoices to customers quickly. Send this via mail or WhatsApp in one click. Send this reel to that friend starting a new business.',
 cap_mg='Kustomersnu pettannu invoice ayakkan digital margangal upayogikkam. Ottakklickil mailo WhatsAppo vazhi ithu ayakkam. Ee reel puthiya business thudangunna aa suhruthinu ayachu kodukku.')

