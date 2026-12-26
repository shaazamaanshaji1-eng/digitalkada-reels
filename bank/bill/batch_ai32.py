# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld148', 'shop_owner', 'A', 'shop', 'ഡിജിറ്റൽ ഇൻവോയ്സിങ് എന്തിന് വേണം?', [('A', 'wide', 'സുരേഷേ, ഡിജിറ്റൽ ഇൻവോയ്സിങ് എന്തിന് വേണം?'), ('V', 'V', 'ബിനൂ, കടയിലെ കണക്കുകൾ സൂക്ഷിക്കാൻ ഇത് വളരെ വേഗത്തിലാണ്.'), ('A', 'A', 'ഇതിൽ എന്തൊക്കെ ഉൾപ്പെടുത്താം?'), ('V', 'wide', 'ഉൽപ്പന്നങ്ങളുടെ വിവരങ്ങളും ജിഎസ്ടി വിവരങ്ങളും ചേർക്കാം.'), ('V', 'V', 'ഇതുവഴി ബില്ലുകൾ നഷ്ടപ്പെടാതെ സൂക്ഷിക്കാൻ കഴിയും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നടപ്പിലാക്കാം.')],
 'കണക്കുകൾ സൂക്ഷിക്കാൻ\nഡിജിറ്റൽ ഇൻവോയ്സ് ശീലമാക്കൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ഡിജിറ്റൽ ഇൻവോയ്സിങ് വഴി കടയിലെ കണക്കുകൾ എങ്ങനെ എളുപ്പമാക്കാം എന്ന് നോക്കൂ. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='See how to simplify shop accounts with digital invoicing. Share your thoughts.',
 cap_mg='Digital invoicing vazhi kadayile kanakukal engane ellupamakkaam enn nokku. Ningalude abhiprayam parayu.')
