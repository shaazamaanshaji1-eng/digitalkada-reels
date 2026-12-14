# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apt053', 'delivery_business', 'B', 'shop', '3 കാര്യം: ആപ്പ് തുടങ്ങുമ്പോൾ അറിയേണ്ടവ', [('A', 'wide', 'സുരേഷേ, ആപ്പ് തുടങ്ങുമ്പോൾ മൂന്ന് പ്രധാന കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'ബിനൂ, ആദ്യം കസ്റ്റമർക്ക് ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യാൻ താല്പര്യം ഉണ്ടോ?'), ('A', 'A', 'രണ്ടാമത് സ്റ്റോറുകളിലെ നിരക്കുകളും പരിശോധനകളും.'), ('V', 'wide', 'മൂന്നാമത് ഭാവിയിലെ അപ്ഡേറ്റുകളുടെ ചെലവ്.')],
 'ശരിയായ തീരുമാനം\nബിസിനസ് വളർത്തും', topics.CTAS['app'][0], theme='tip',
 cap_ml='ആപ്പ് തുടങ്ങുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കേരളത്തിലെ ബിസിനസ് ഉടമകൾക്ക് ഒരു ചെറിയ ടിപ്പ്. ഇത് ആവശ്യമുളള സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 essential things to know before starting a mobile app project for your business. Quick tech tips for shop owners. Send this to a friend who needs it.',
 cap_mg='3 karyangal: App thudangunnumbol arinjirikkaneda mukhyapetta karyangal enthanu? Kerala business udamakalkkai oru chinna tip. Ithu avashyamulla koottukarkku ayachu kodukku.')

