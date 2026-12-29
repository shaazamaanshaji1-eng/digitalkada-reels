# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd256', 'shop_owner', 'B', 'shop', 'എഐ എഴുതുന്ന വിവരങ്ങളിൽ തെറ്റുകൾ വരുമോ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിന്റെ കണ്ടന്റ് എഐ ഉപയോഗിച്ച് എഴുതുമ്പോൾ തെറ്റുകൾ വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ഗൈഡ്\u200cലൈനുകൾ നൽകിയില്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ വന്നേക്കാം.'), ('A', 'A', 'അത് ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ഉൽപ്പന്നങ്ങളുടെ വിവരങ്ങളും ശൈലിയും എന്തൊക്കെയാണെന്ന് കൃത്യമായി നൽകണം.'), ('V', 'V', 'മനുഷ്യരുടെ നേരിട്ടുള്ള പരിശോധന ഉണ്ടെങ്കിൽ മാത്രമേ പോസ്റ്റുകൾ നൽകാവൂ.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ പോസ്റ്റുകൾ പരിശോധിച്ച ശേഷം മാത്രം പബ്ലിഷ് ചെയ്യാം.')],
 'എഐ എഴുതിയ വിവരങ്ങൾ ഓട്ടോമേറ്റ്\nചെയ്യും മുൻപ് പരിശോധിക്കണം', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ എഴുതുന്ന കണ്ടന്റുകളിൽ ചിലപ്പോൾ പിശകുകൾ വരാം. ഉൽപ്പന്നങ്ങളുടെ വിവരങ്ങൾ കൃത്യമായി പരിശോധിച്ച ശേഷമേ പോസ്റ്റ് ചെയ്യാവൂ. സ്വന്തമായി കണ്ടന്റ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='AI generated content can sometimes contain errors. Always set clear parameters and verify product details before scheduling. Send this to a friend doing content.',
 cap_mg='AI ezhuthunna content-il thettukal varaam. Post cheyyum munpu details verify cheyyanam. Send this to a friend doing content.')
