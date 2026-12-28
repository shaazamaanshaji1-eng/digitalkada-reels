# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd207', 'small_shop', 'B', 'teashop', 'നെറ്റ് ഇല്ലാതെയും വിവരങ്ങൾ കാണാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഇന്റർനെറ്റ് ഇല്ലാത്തപ്പോഴും വെബ്സൈറ്റ് തുറക്കാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, പിഡബ്ല്യുഎ വഴി ഓഫ്\u200cലൈനിലും ചില പേജുകൾ കാണാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് സാധ്യമാകുന്നത്?'), ('V', 'wide', 'കാഷെ മെമ്മറി വഴി വിവരങ്ങൾ സേവ് ചെയ്തു വെക്കും.'), ('V', 'V', 'നെറ്റ് കിട്ടുമ്പോൾ വീണ്ടും അപ്ഡേറ്റ് ആകും.'), ('A', 'wide', 'കസ്റ്റമേഴ്സിന് ഇത് വളരെ ഉപയോഗപ്പെടും.')],
 'നെറ്റ് ഇല്ലാതെയും\nവിവരങ്ങൾ കാണാം', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഇന്റർനെറ്റ് കണക്ഷൻ ഇല്ലാത്തപ്പോഴും പിഡബ്ല്യുഎ വെബ്സൈറ്റ് എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് നോക്കൂ.',
 cap_en='See how a PWA website works even when there is no internet connection.',
 cap_mg='Internet connection illathappozhum PWA website engane pravarthikkunnu ennu nokku.')
