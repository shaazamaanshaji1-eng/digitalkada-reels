# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld098', 'wholesale', 'B', 'office', 'ആര് പണം തന്നു, ആര് ചെയ്തില്ല?', [('A', 'wide', 'രാഹുലേ, ആര് പണം തന്നു, ആര് ചെയ്തില്ല എന്ന് എങ്ങനെ ട്രാക്ക് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ഡിജിറ്റൽ ബില്ലിംഗ് സിസ്റ്റം ഉപയോഗിച്ചാൽ ഇത് എളുപ്പമാണ്.'), ('A', 'A', 'എല്ലാ പെയ്മെന്റും ഒരേ സ്ഥലത്ത് കിട്ടുമോ?'), ('V', 'wide', 'അതെ, ഓട്ടോമാറ്റിക് രസീതുകൾ വഴി ആര് തന്നു എന്ന് കാണാം.'), ('V', 'V', 'ബാക്കി തരാനുള്ളവരുടെ കണക്ക് കൃത്യമായി അറിയാൻ പറ്റും.'), ('A', 'wide', 'ഇത് എന്റെ ബുദ്ധിമുട്ട് കുറയ്ക്കും.')],
 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കൂ\nഓട്ടോമാറ്റിക് രസീത് ഉപയോഗിക്കൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ആര് പണം തന്നു എന്ന് എങ്ങനെ ട്രാക്ക് ചെയ്യാം? ഡിജിറ്റൽ ബില്ലിംഗ് വഴി കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാം.',
 cap_en='How to track who paid? Keep your accounts accurate with digital billing systems.',
 cap_mg='Aaru panam thannu ennu engane track cheyyam? Digital billing vazhi kanakukal kuthikkam.')

duo('bld101', 'shop_owner', 'A', 'shop', 'ആര് പേ ചെയ്തു എന്ന് എങ്ങനെ അറിയും?', [('A', 'wide', 'സുരേഷേ, ആര് പേ ചെയ്തു, ആര് ചെയ്തില്ല എന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ബിനൂ, ഓൺലൈൻ പേയ്മെന്റ് ലിങ്ക് വഴി പണം വന്നാൽ ഉടൻ അറിയാം.'), ('A', 'A', 'നമ്മൾ ഓരോന്നായി ചെക്ക് ചെയ്യേണ്ടി വരില്ലേ?'), ('V', 'wide', 'അതിന്റെ ആവശ്യമില്ല, സിസ്റ്റം ഓട്ടോമാറ്റിക്കായി അപ്ഡേറ്റ് ചെയ്യും.'), ('V', 'V', 'ആരെങ്കിലും തരാൻ ഉണ്ടെങ്കിൽ ലിസ്റ്റ് കാണിച്ചു തരും.'), ('A', 'wide', 'ഇത് എന്റെ സമയം ഒരുപാട് ലാഭിക്കും.')],
 'പെയ്മെന്റുകൾ ട്രാക്ക് ചെയ്യൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ആര് പണം തന്നു എന്ന് എങ്ങനെ ട്രാക്ക് ചെയ്യാം? ഈ മാർഗ്ഗം പരീക്ഷിച്ചു നോക്കൂ.',
 cap_en='How to track who paid? Try this method to save your time.',
 cap_mg='Aaru panam thannu ennu engane track cheyyam? Ee margam pareekshichu nokku.')

duo('bld102', 'wholesale', 'A', 'office', 'ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈനായി ഉണ്ടാക്കാം?', [('A', 'wide', 'രാഹുലേ, ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈനായി ഉണ്ടാക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, ശരിയായ ബില്ലിംഗ് ആപ്ലിക്കേഷൻ ഉപയോഗിച്ച് ഇത് ചെയ്യാം.'), ('A', 'A', 'ഇതിൽ എന്തൊക്കെ വിവരങ്ങൾ നൽകേണ്ടി വരും?'), ('V', 'wide', 'ജിഎസ്ടി നമ്പറും കസ്റ്റമറുടെ വിവരങ്ങളും ചേർക്കണം.'), ('V', 'V', 'ഇത് വഴി തെറ്റുകൾ ഒഴിവാക്കാൻ സാധിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഇത് നോക്കാം.')],
 'ഇൻവോയ്സ് ഓൺലൈൻ ആക്കൂ\nകണക്കുകൾ സൂക്ഷിക്കൂ', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈനായി ഉണ്ടാക്കുന്നത് എങ്ങനെയെന്ന് ഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to your friend who needs to know how to make GST invoices online.',
 cap_mg='GST invoice online aayi undakkunnathu engane ennu ee suhruthinu ayachu kodukku.')

