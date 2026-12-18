# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd096', 'sales_team', 'B', 'office', 'സെയിൽസ് ടീമിന്റെ പ്രകടനം ഫോണിൽ കാണാമോ?', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീമിന്റെ പ്രകടനം ഫോണിൽ കാണാമോ?'), ('V', 'V', 'നേഹേ, ഡാഷ്ബോർഡ് ഉപയോഗിച്ച് അവരുടെ പ്രവർത്തനങ്ങൾ എളുപ്പത്തിൽ കാണാം.'), ('A', 'A', 'ടീം അംഗങ്ങളുടെ കണക്കുകൾ എങ്ങനെയാണ് ലഭിക്കുന്നത്?'), ('V', 'wide', 'അവർ ചെയ്യുന്ന കാര്യങ്ങൾ സിസ്റ്റത്തിൽ ഓട്ടോമാറ്റിക്കായി അപ്ഡേറ്റ് ആകും.'), ('V', 'V', 'ദിവസേനയുള്ള ലക്ഷ്യങ്ങൾ എത്രത്തോളം ആയി എന്ന് അറിയാൻ പറ്റും.'), ('A', 'wide', 'ഇത് പരിശോധിക്കാൻ പ്രത്യേക ആപ്പ് വേണോ?')],
 'സെയിൽസ് ടീം വിവരങ്ങൾ\nഒരൊറ്റ സ്ക്രീനിൽ കാണാം.', topics.CTAS['dash'][0], theme='new',
 cap_ml='സെയിൽസ് ടീമിന്റെ ദിവസേനയുള്ള പ്രവർത്തനങ്ങളും പ്രകടനവും ഫോണിൽ ഒരൊറ്റ സ്ക്രീനിൽ എങ്ങനെ കാണാമെന്ന് നോക്കാം. ഈ രീതി പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Check your sales team performance easily on your phone screen. How do you track your team?',
 cap_mg='Sales team-inte prakanam phone-il engane kaanaam? Ningal enganeya team-ine track cheyyunnathu?')
