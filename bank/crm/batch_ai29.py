# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd132', 'service_business', 'A', 'cafe', 'സിആർഎം തിരഞ്ഞെടുക്കാൻ എന്ത് ചോദിക്കണം?', [('A', 'wide', 'റോഷാ, ബിസിനസിന് സിആർഎം എങ്ങനെ തിരഞ്ഞെടുക്കും?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നമ്മുടെ ടീമിന് റെഡിമേഡ് മതിയോ അതോ കസ്റ്റം വേണോ എന്ന് അറിയണം.'), ('A', 'A', 'അത് എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'wide', 'ആവശ്യമുള്ള ഫീച്ചറുകളും സ്ക്രീനുകളുടെ എണ്ണവുമാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('V', 'V', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ് എന്നിവയെക്കുറിച്ചും ആദ്യം ചോദിച്ച് മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ച് തീരുമാനിക്കാം.')],
 'ആവശ്യം അറിഞ്ഞു തിരഞ്ഞെടുക്കൂ\nസിആർഎം ശരിയാക്കൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് അനുയോജ്യമായ സിആർഎം എങ്ങനെ തിരഞ്ഞെടുക്കാം? ഫീച്ചറുകളും ഹോസ്റ്റിംഗും അനുസരിച്ച് കാര്യങ്ങൾ പ്ലാൻ ചെയ്യൂ.',
 cap_en='How do you choose the right CRM for your business? Understand what factors and features influence the setup before deciding.',
 cap_mg='Nangalude businessinu anuyojyamaya CRM engane thiranjedukkaam? Featuresum hostingum anusarichu kaaryangal plan cheyyoo.')
