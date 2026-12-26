# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd225', 'shop_owner', 'A', 'shop', 'AI വഴി ഗ്രാഫിക്സ് തനിയെ വരുമോ?', [('A', 'wide', 'സുരേഷേ, ഡിസൈനർ ഇല്ലാതെ എഐ വഴി ഗ്രാഫിക്സ് കിട്ടുമോ?'), ('V', 'V', 'ബിനൂ, അതെ, ലളിതമായ ഡിസൈനുകൾ എഐ ടൂളുകൾ തരും.'), ('A', 'A', 'അത് ബ്രാൻഡിനു ചേരുമോ?'), ('V', 'wide', 'നമ്മുടെ കളറും ഫോണ്ടും അതിൽ സെറ്റ് ചെയ്തു നൽകാം.'), ('V', 'V', 'എങ്കിലും കൃത്യതയ്ക്കായി ഒരു മനുഷ്യന്റെ നോട്ടം വേണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഒന്നു പരീക്ഷിച്ചു നോക്കട്ടെ.')],
 'ബ്രാൻഡ് ലുക്ക്\nതനിയെ വരുമ്പോൾ', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ ടൂളുകൾ ഉപയോഗിച്ച് ഗ്രാഫിക്സ് ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കടകൾക്ക് ഇത് എങ്ങനെ ഉപയോഗിക്കാം? സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to keep in mind when making graphics using AI tools. How can shops use this? Send this to your friends.',
 cap_mg='AI tools upayogichu graphics undakkumbol sradhikkenda karyangal. Kadakkal ithu engane upayogikkam?')
