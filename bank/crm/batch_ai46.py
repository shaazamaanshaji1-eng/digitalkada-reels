# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd205', 'trader', 'A', 'shop', 'എക്സലിൽ ലീഡ്സ്: എന്താണ് പ്രോബ്ലം?', [('A', 'wide', 'സുരേഷേ, ഞങ്ങൾ കസ്റ്റമർ വിവരങ്ങൾ എക്സൽ ഷീറ്റിലാണ് സൂക്ഷിക്കുന്നത്, കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'ബിനൂ, സ്റ്റാഫ് മാറുമ്പോഴും ഒരേ സമയം പലർ ഉപയോഗിക്കുമ്പോഴും ഡാറ്റ തെറ്റാം.'), ('A', 'A', 'അപ്പോൾ എക്സൽ മാത്രം പോര അല്ലേ?'), ('V', 'wide', 'അതെ, സെയിൽസ് ടീമിന് ഓരോ കസ്റ്റമറുടെയും നിലവിലെ അവസ്ഥ അറിയാൻ സിആർഎം വേണം.'), ('V', 'V', 'പുതിയ കസ്റ്റമർ, ക്വോട്ടേഷൻ കൊടുത്തവർ എന്നിങ്ങനെ തരംതിരിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'എന്നാൽ എക്സലിൽ നിന്ന് മാറ്റി ചിന്തിക്കാം.')],
 'എക്സൽ മാറ്റി ചിന്തിക്കൂ\nസിആർഎം തുടങ്ങൂ', topics.CTAS['crm'][0], theme='faq',
 cap_ml='എക്സൽ ഷീറ്റിൽ ലീഡ്സ് സൂക്ഷിക്കുന്നത് കൊണ്ടുണ്ടാകുന്ന പ്രശ്നങ്ങൾ അറിയാമോ? ബിസിനസ് വളരുമ്പോൾ സിആർഎം സിസ്റ്റത്തിലേക്ക് മാറുന്നതാണ് നല്ലത്. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Still managing leads on Excel spreadsheets? Upgrading to a custom or ready-made CRM brings better clarity to your sales process. How do you store your customer leads?',
 cap_mg='Excel sheet-il leads sookshikkunnathu kondundakunna prashnangal ariyaamo? Business valarumbol CRM system-ilekku maarunnathanu nallathu. Ningalude abhiprayam enthanu?')

duo('crd210', 'service_business', 'A', 'gulfoffice', 'കസ്റ്റമർ വിവരങ്ങൾ ഒരിടത്ത് കാണണോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ സർവീസ് ബിസിനസ് ഫോളോ അപ്പ് നോക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ഷഹാനേ, നാട്ടിലെ ടീം ഉപയോഗിക്കുന്ന സിആർഎം ഓൺലൈനായി താങ്കൾക്കും കാണാം.'), ('A', 'A', 'അപ്പോൾ ഓരോ എൻക്വയറിയുടെയും അവസ്ഥ മനസ്സിലാകുമോ?'), ('V', 'wide', 'അതെ, പുതിയ ആൾക്കാരെ വിളിച്ചോ ക്വോട്ടേഷൻ നൽകിയോ എന്ന് നേരിട്ട് അറിയാം.'), ('V', 'V', 'ലോകത്ത് എവിടെയിരുന്നും സ്ഥാപനത്തിന്റെ പ്രവർത്തനങ്ങൾ നിരീക്ഷിക്കാം.'), ('A', 'wide', 'ഇനി ബിസിനസ് കാര്യം എളുപ്പത്തിൽ അറിയാം.')],
 'ഗൾഫിലുള്ള പ്രവാസി സുഹൃത്തിന്\nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് ഫോളോ അപ്പ് നിരീക്ഷിക്കാൻ സിആർഎം സഹായിക്കും. വിദേശത്തുള്ള നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Monitor your business leads and follow-ups in Kerala right from the Gulf using a cloud CRM system. Send this to a friend in the Gulf running a business in Kerala.',
 cap_mg='Gulf-ilirunnu naattile business follow-up nireekshikkan CRM sahayikkum. Videshathulla ningalude suhruthinnu ee video ayachu kodukkoo.')

