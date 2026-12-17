# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd095', 'coach', 'A', 'classroom', 'AI ഗ്രാഫിക്സ് തനിയെ വരാൻ എന്ത്?', [('A', 'wide', 'ആദർശേ, ഡിസൈനുകൾ തനിയെ ഉണ്ടാക്കാൻ എഐ സഹായിക്കുമോ?'), ('V', 'V', 'നിമ്മീ, അതെ, ആവശ്യത്തിന് പ്രോംപ്റ്റുകൾ നൽകിയാൽ മതി.'), ('A', 'A', 'അത് എല്ലാ ആവശ്യങ്ങൾക്കും ഉപയോഗിക്കാമോ?'), ('V', 'wide', 'ചിലപ്പോഴൊക്കെ ചെറിയ മാറ്റങ്ങൾ വരുത്തേണ്ടി വരും.'), ('V', 'V', 'പൂർണ്ണമായി എഐയെ മാത്രം ആശ്രയിക്കരുത്.'), ('A', 'wide', 'മനസ്സിലായി, ഡിസൈൻ ക്വാളിറ്റി നമ്മൾ നോക്കണം.')],
 'ഡിസൈനുകൾ തനിയെ വരുമ്പോൾ\nക്വാളിറ്റി പരിശോധിക്കണം', topics.CTAS['aic'][0], theme='faq',
 cap_ml='എഐ ഉപയോഗിച്ച് ഗ്രാഫിക്സ് തനിയെ ഉണ്ടാക്കുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം? അറിയാൻ ഈ വീഡിയോ കാണുക.',
 cap_en='What to keep in mind when generating graphics using AI. Watch to learn more.',
 cap_mg='AI graphics undakkumbol sradhikka வேண்டிய karyangal.')

duo('acd096', 'shop_owner', 'A', 'shop', 'ഷോപ്പ് കണ്ടന്റ് എഐ വഴി ചെയ്യാമോ?', [('A', 'wide', 'സുരേഷേ, ഞങ്ങളുടെ ചെറിയ ഷോപ്പിന് എഐ വഴി പോസ്റ്റ് ഇടാമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ആശയങ്ങളും ക്യാപ്ഷനുകളും എഐ തരും.'), ('A', 'A', 'അത് ഞങ്ങളുടെ ബിസിനസിന് ഇണങ്ങുമോ?'), ('V', 'wide', 'നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾക്ക് അനുസരിച്ച് റൂൾസ് നൽകണം.'), ('V', 'V', 'അങ്ങനെ ചെയ്താൽ സമയം വളരെ ലാഭിക്കാം.'), ('A', 'wide', 'ഞാൻ അടുത്ത മാസം മുതൽ ഇത് പരീക്ഷിക്കാം.')],
 'ഷോപ്പിനായി എഐ വഴി\nകണ്ടന്റ് ഉണ്ടാക്കാം', topics.CTAS['aic'][0], theme='new',
 cap_ml='ചെറിയ ഷോപ്പുകൾക്കായി എഐ ഉപയോഗിച്ച് എങ്ങനെ കണ്ടന്റ് തയാറാക്കാം? ഈ വഴി ഒന്ന് നോക്കൂ.',
 cap_en='How small shop owners can create content using AI tools. Check this out.',
 cap_mg='Cheriya shopukalkayi AI use cheythu content undakkum vidham.')
