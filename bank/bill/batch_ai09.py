# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld045', 'shop_owner', 'B', 'shop', 'ഓട്ടോമാറ്റിക് റീസിപ്റ്റ് എങ്ങനെ നൽകാം?', [('A', 'wide', 'സുരേഷേ, പണം ലഭിച്ച ഉടൻ റീസിപ്റ്റ് അയക്കണം'), ('V', 'V', 'ബിനൂ, ഇത് സ്വയം ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'ഡിജിറ്റൽ സംവിധാനങ്ങൾ വഴി സാധിക്കും'), ('V', 'wide', 'സമയം വളരെ ലാഭിക്കാം')],
 'സമയം ലാഭിക്കാൻ\nഡിജിറ്റൽ വഴികൾ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ഓട്ടോമാറ്റിക് റീസിപ്റ്റ് നൽകുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ഇത് നിങ്ങളുടെ സമയം ലാഭിക്കും. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to give automatic receipts. This saves your time. Send this reel to your friend.',
 cap_mg='Automatic receipt nalkunnathu engane ennu nokkaam. Ithu niranja time labhikkum. Share this reel to your friend.')
