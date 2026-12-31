# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crt192', 'sales_team', 'B', 'gulfoffice', '3 കാര്യം: സെയിൽസ് സിആർഎം ചെയ്യുമ്പോൾ', [('A', 'wide', 'ആസിഫേ, സെയിൽസ് സിആർഎം ക്രമീകരിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ഷഹാനേ, ഒന്ന്, ടീമിലെ അംഗങ്ങൾക്ക് ഉപയോഗിക്കാൻ ലളിതമായിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഫോളോ അപ്പ് തിയതികളും നോട്ട്സും ചേർക്കാൻ സൗകര്യം വേണം.'), ('V', 'V', 'മൂന്ന്, ബിസിനസ് ആവശ്യത്തിന് അനുസരിച്ച് ഫീച്ചറുകൾ ഉള്ളത് തിരഞ്ഞെടുക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ മനസ്സിൽ വെച്ച് ഞാൻ സിആർഎം നോക്കാം.')],
 'ശരിയായ സിആർഎം തിരഞ്ഞെടൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['crm'][0], theme='tip',
 cap_ml='സെയിൽസ് സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ഉപയോഗിക്കാനുള്ള ലാളിത്യവും ആവശ്യമായ ഫീച്ചറുകളും ശ്രദ്ധിക്കണം. ശരിയായ സിആർഎം പ്രവർത്തനങ്ങൾ വേഗത്തിലാക്കും. സിആർഎം തിരഞ്ഞെടുക്കുന്നതിൽ സംശയമുണ്ടോ?',
 cap_en='When choosing a sales CRM, focus on ease of use and essential follow-up features. Tailor it to your business needs. Got questions on choosing a CRM?',
 cap_mg='Sales CRM thiranjedukkumbol upayogikkanulla laalithyavum aavashyamaaya feature-ukalum shraddhikkanam. Sharikkulla CRM pravarthanangal vegathilaakkum. CRM thiranjedukkunnathil samshayamundoo?')

