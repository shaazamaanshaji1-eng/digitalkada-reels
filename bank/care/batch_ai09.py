# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd042', 'email_problem', 'A', 'shop', 'ബിസിനസ് ഇമെയിൽ എന്തിന് ഉപയോഗിക്കണം?', [('A', 'wide', 'സുരേഷേ, സാധാരണ മെയിലിന് പകരം സ്വന്തം ഡൊമെയ്ൻ വേണം.'), ('V', 'V', 'ബിനൂ, അത് കൊണ്ട് എന്താണ് പ്രയോജനം?'), ('A', 'A', 'ബ്രാൻഡിന്റെ വിശ്വാസ്യത കൂട്ടാൻ ഇത് സഹായിക്കും.'), ('V', 'wide', 'വ്യക്തിഗത മെയിലിനേക്കാൾ പ്രൊഫഷണൽ ലുക്ക് കിട്ടും.')],
 'ബിസിനസ് ഇമെയിൽ വഴി\nവിശ്വാസ്യത വളർത്താം.', topics.CTAS['care'][0], theme='new',
 cap_ml='എന്തുകൊണ്ടാണ് ബിസിനസ് ഇമെയിൽ ഐഡി ആവശ്യമായി വരുന്നത്? കസ്റ്റമേഴ്സിന് വിശ്വാസ്യത തോന്നാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിന് സ്വന്തം ഇമെയിൽ ഉണ്ടോ?',
 cap_en='Why do you need a business email? It builds trust with your customers. Does your shop use a custom email domain?',
 cap_mg='Business email enthinu theerumanikkanam? Customers-inu vishwasatha kootan ithu sahayamakum. Ningalude shop-il ithundo?')

duo('dmt044', 'domain_lost', 'B', 'classroom', '3 കാര്യം: ഡൊമെയ്ൻ സുരക്ഷ ഉറപ്പാക്കാൻ', [('A', 'wide', 'ആദർശേ, ഡൊമെയ്ൻ സ്വന്തം പേരിൽ തന്നെ രജിസ്റ്റർ ചെയ്യുക.'), ('V', 'V', 'നിമ്മീ, ആരാണ് ഇത് കൈകാര്യം ചെയ്യുന്നത്?'), ('A', 'A', 'ലോഗിൻ വിവരങ്ങൾ എപ്പോഴും കയ്യിൽ കരുതുക.'), ('V', 'wide', 'മറ്റുള്ളവരെ ആശ്രയിക്കുമ്പോൾ ഈ വിവരം ഓർക്കുക.')],
 'സ്വന്തം നിയന്ത്രണത്തിൽ\nഡൊമെയ്ൻ സൂക്ഷിക്കുക.', topics.CTAS['care'][0], theme='tip',
 cap_ml='ഡൊമെയ്ൻ സുരക്ഷയ്ക്കായി ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? സ്വന്തം പേരിൽ രജിസ്റ്റർ ചെയ്യാൻ എപ്പോഴും ശ്രദ്ധിക്കുക. ഇത് മറ്റുള്ളവർക്ക് കൈമാറുമ്പോൾ അറിയേണ്ടത്.',
 cap_en='3 things to secure your domain properly. Always keep it in your own name. What do you check before handing over access?',
 cap_mg='3 karyam: Domain surakshakkayi shradhikkendathu. Swantham peril thanne registor cheyyuka. Ningal ithu check cheythto?')
