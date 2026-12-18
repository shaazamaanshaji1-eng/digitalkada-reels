# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd110', 'email_problem', 'A', 'shop', 'ബിസിനസ് ഇമെയിൽ ഐഡി\nഎന്തിനാണ് ഉപയോഗിക്കുന്നത്?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ കടയുടെ പേരിൽ ഇമെയിൽ ഐഡി വേണമെന്ന് പറയുന്നത് എന്തിനാണ്?'), ('V', 'V', 'ബിനൂ, സാധാരണ ജിമെയിൽ ഉപയോഗിക്കുന്നതിനേക്കാൾ വിശ്വാസ്യത ബിസിനസ് ഇമെയിലിനാണ്.'), ('A', 'A', 'അത് കസ്റ്റമേഴ്സിന് പെട്ടെന്ന് മനസ്സിലാകുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഇൻഫോ അറ്റ് യുവർ ബിസിനസ് ഡോട്ട് കോം എന്നത് പ്രൊഫഷണൽ ലുക്ക് നൽകും.'), ('V', 'V', 'ബ്രാൻഡിന്റെ പേര് ഓരോ മെയിലിലും ആളുകൾ ശ്രദ്ധിക്കുകയും ചെയ്യും.'), ('A', 'wide', 'അതുകൊണ്ട് ബിസിനസ് കൂടുതൽ സീരിയസ് ആണെന്ന് അവർക്ക് തോന്നും അല്ലേ?')],
 'ബ്രാൻഡ് വളർത്താൻ\nബിസിനസ് ഇമെയിൽ', topics.CTAS['care'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് കൂടുതൽ പ്രൊഫഷണൽ ആക്കാൻ ബിസിനസ് ഇമെയിൽ സഹായിക്കും. കസ്റ്റമേഴ്സിന് നിങ്ങളുടെ ബ്രാൻഡിലുള്ള വിശ്വാസം വർദ്ധിപ്പിക്കാൻ ഇത് നല്ലതാണ്. നിങ്ങളുടെ ബിസിനസ്സിന് ഇമെയിൽ ഉണ്ടോ?',
 cap_en='Professional business emails build trust with your customers. It makes your brand look more serious and established. Does your business have a custom email?',
 cap_mg='Ningalude business kooduthal professional aakkan business email sahayikkum. Customersinu ningalude brandilulla vishwasam vardhippikkaan ithu nallathannu. Ningalude businessinu email undo?')
