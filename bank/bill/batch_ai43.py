# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld207', 'service_business', 'A', 'office', 'പേയ്മെന്റ് ലിങ്ക് അയക്കുന്ന എളുപ്പവഴി', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർക്ക് വാട്സാപ്പിൽ പേയ്മെന്റ് ലിങ്ക് അയക്കാൻ എങ്ങനെ?'), ('V', 'V', 'നേഹേ, ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ വഴി നേരിട്ട് ലിങ്ക് ഷെയർ ചെയ്യാം.'), ('A', 'A', 'ഇതിൽ യുപിഐ ക്യുആർ കോഡ് ഉൾപ്പെടുത്താൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ക്യുആർ കോഡും ലിങ്കും ഒന്നിച്ച് അയക്കാം.'), ('V', 'V', 'പണം നൽകിയ ഉടൻ ഓട്ടോമാറ്റിക് റസീപ്റ്റ് പോകും.'), ('A', 'wide', 'ഇത് കസ്റ്റമർക്കും വളരെ സൗകര്യമാണ്.')],
 'വാട്സാപ്പിൽ ബില്ലും\nലിങ്കും അയക്കാം', topics.CTAS['bill'][0], theme='new',
 cap_ml='വാട്സാപ്പിൽ പേയ്മെന്റ് ലിങ്ക് അയക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. കസ്റ്റമർക്ക് ബില്ലും യുപിഐ ലിങ്കും വളരെ പെട്ടെന്ന് അയച്ചു കൊടുക്കാം. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Look at how to send payment links on WhatsApp. You can send bills and UPI links to customers very quickly. Send this to your friend starting a shop.',
 cap_mg='WhatsApp-il payment link ayakkunnathu enganeyennu nokkoonao. Customer-kku bill-um UPI link-um valiya pettannu ayachu kodukkam. Friend starting a shop-inu ith ayachu kodukku.')

