# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld092', 'service_business', 'A', 'office', 'ഓൺലൈൻ ഇൻവോയ്സ് അയക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റുകൾക്ക് പെട്ടെന്ന് ഇൻവോയ്സ് അയക്കാൻ പറ്റിയ വഴി ഏതാണ്?'), ('V', 'V', 'നേഹേ, ഡിജിറ്റൽ ഇൻവോയ്സ് വഴിയാക്കാം.'), ('A', 'A', 'അത് മെയിലിൽ അയക്കാമോ?'), ('V', 'wide', 'തീർച്ചയായും, വാട്സാപ്പിലും മെയിലിലും ഒരേസമയം അയക്കാം.'), ('V', 'V', 'കസ്റ്റമർ ഉടൻ തന്നെ കാണും.'), ('A', 'wide', 'ഇത് സമയം ലാഭിക്കും.')],
 'ഡിജിറ്റൽ ഇൻവോയ്സ്\nവളരെ വേഗത്തിൽ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ക്ലയന്റുകൾക്ക് ഓൺലൈൻ ഇൻവോയ്സ് അയക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. നിങ്ങളുടെ ബിസിനസ്സ് വേഗത്തിലാക്കൂ. ഈ റീൽ ഒരു ഫ്രണ്ടിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='See how to send online invoices to clients. Speed up your business. Send this reel to a friend starting a shop.',
 cap_mg='Clients-ku online invoice ayakkunnathu engane ennu nookku. Ningalude business veegattilakku. Ithu oru frindinu ayachukodukku.')

