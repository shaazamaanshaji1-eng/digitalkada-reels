# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd202', 'shop_owner', 'A', 'teashop', 'എഐ വഴി ഷോപ്പ് കണ്ടന്റ് ചെയ്യാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഞങ്ങളുടെ ഷോപ്പിലെ വിശേഷങ്ങൾ എഐ വഴി ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, പ്രൊഡക്റ്റ് വിവരങ്ങൾ നൽകിയാൽ എഐ സഹായിക്കും.'), ('A', 'A', 'അത് ചെയ്യുമ്പോൾ എന്തെങ്കിലും പ്രശ്നങ്ങൾ വരുമോ?'), ('V', 'wide', 'മനുഷ്യന്റെ മേൽനോട്ടം ഇല്ലാതെ പൂർണ്ണമായി വിടരുത്.'), ('V', 'V', 'ഗുണനിലവാരം ഉറപ്പാക്കാൻ നമ്മൾ തന്നെ നോക്കണം.'), ('A', 'wide', 'അപ്പോൾ എഐയും നമ്മളും ചേർന്നാണ് ഇത് ചെയ്യേണ്ടത്.')],
 'എഐയും മനുഷ്യന്റെ\nമേൽനോട്ടവും ഒരുമിച്ച്.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ഷോപ്പിന്റെ ആവശ്യങ്ങൾക്കായി എഐ ടൂളുകൾ ഉപയോഗിക്കുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം എന്ന് നോക്കാം.',
 cap_en="Can you manage your shop content using AI? Let's check how to do it safely.",
 cap_mg='Shop content AI vach cheyybol sradhikkanulla karyangal.')
